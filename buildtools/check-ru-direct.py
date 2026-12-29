#!/usr/bin/env python3
import argparse
import json
import re
import subprocess
from pathlib import Path
from urllib.request import urlopen

DATA = Path(__file__).resolve().parents[1] / "data"
REPO = "https://github.com/kyoresuas/ru-direct.git"
SOURCE = "https://raw.githubusercontent.com/kyoresuas/ru-direct"
MARKER = "# ru-direct "
MAX_CHANGES = 25
GROUPS = {"banks": "Банки", "payments": "Платежи", "government": "Государственные сервисы"}
HOST = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?(?:\.[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?)*\.[a-z][a-z0-9-]{1,62}")
EXCLUDED = {
    "bankiros.ru",
    "crash.ant.sberbank.ru",
    "ext.clickstream.sberbank.ru",
    "gov.ru",
    "metrics.prom.third-party-app.sberdevices.ru",
    "pushmarketing.sberbank-tele.com",
    "rkn.gov.ru",
    "stat.online.sberbank.ru",
    "tracker-api.my.com",
}
CONFLICT_CATEGORIES = (
    "category-geoblock-ru", "category-ads", "win-spy", "telegram", "youtube",
    "github", "google-play", "google-deepmind", "twitch-ads", "torrent",
)


def load_rules(category):
    for line in (DATA / category).read_text().splitlines():
        rule = line.partition("#")[0].strip().split()
        if not rule:
            continue
        kind, separator, value = rule[0].partition(":")
        if not separator:
            yield "domain", kind
        elif kind == "include":
            yield from load_rules(value)
        else:
            yield kind, value


def matches(host, kind, value):
    if kind == "full":
        return host == value
    if kind == "domain":
        return host == value or host.endswith("." + value)
    if kind == "keyword":
        return value in host
    if kind == "regexp":
        return bool(re.search(value, host))
    raise ValueError(f"Неизвестный тип правила: {kind}")


def load_source(revision):
    seen = set()
    groups = {}
    for group in GROUPS:
        with urlopen(f"{SOURCE}/{revision}/config/services/{group}.json", timeout=15) as response:
            catalog = json.load(response)
        hosts = {host for service in catalog["services"] for host in service["domains"]}
        if not hosts or any(len(host) > 253 or not HOST.fullmatch(host) or host.endswith(".-") for host in hosts):
            raise ValueError(f"Недопустимый или пустой каталог {group}")
        groups[group] = sorted(hosts - seen - EXCLUDED)
        seen.update(hosts)
    return groups


def current_snapshot(content):
    prefix, marker, section = content.partition(MARKER)
    revision, _, section = section.partition("\n")
    if not marker or not re.fullmatch(r"[a-f0-9]{40}", revision):
        raise ValueError("Не найдена зафиксированная версия ru-direct")
    section, separator, suffix = section.partition("# >>> AUTO:")
    rules = [line for line in section.splitlines() if line and not line.startswith("#")]
    hosts = {rule.removeprefix("full:") for rule in rules}
    if not hosts or len(hosts) != len(rules) or any(not rule.startswith("full:") for rule in rules):
        raise ValueError("Повтор, пустой снимок или правило, отличное от точного имени хоста")
    return prefix, revision, hosts, separator + suffix


def check_conflicts(hosts):
    for category in CONFLICT_CATEGORIES:
        category_rules = tuple(load_rules(category))
        conflicts = sorted(host for host in hosts if any(matches(host, *rule) for rule in category_rules))
        if conflicts:
            raise ValueError(f"Пересечения с {category}: {', '.join(conflicts)}")
    print(f"Проверено {len(hosts)} точных имён. Пересечений с {len(CONFLICT_CATEGORIES)} категориями нет.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--refresh", action="store_true", help="Обновить рабочий снимок из актуального HEAD")
    parser.add_argument(
        "--accept-large",
        action="store_true",
        help=f"Принять обновление с более чем {MAX_CHANGES} изменениями после ручной сверки diff",
    )
    args = parser.parse_args()
    target = DATA / "category-ru"
    prefix, old_revision, old_hosts, suffix = current_snapshot(target.read_text())
    revision = old_revision
    if args.refresh:
        revision = subprocess.check_output(
            ["git", "ls-remote", "--exit-code", REPO, "HEAD"], text=True, timeout=20
        ).split()[0]
        if not re.fullmatch(r"[a-f0-9]{40}", revision):
            raise ValueError("Не удалось определить коммит ru-direct")
    groups = load_source(revision)
    hosts = {host for group in groups.values() for host in group}
    print(f"ru-direct: {old_revision} → {revision}")
    check_conflicts(hosts)
    added, removed = hosts - old_hosts, old_hosts - hosts
    print(f"Добавлено {len(added)}, удалено {len(removed)}")
    if not args.refresh:
        if added or removed:
            raise ValueError(f"Пропуски: {sorted(added)}. Лишнее: {sorted(removed)}")
        return
    if len(added) + len(removed) > MAX_CHANGES and not args.accept_large:
        raise ValueError(
            f"Больше {MAX_CHANGES} изменений доменов за одну сборку, требуется сверка "
            "(после проверки diff запустите с --accept-large)"
        )
    if revision == old_revision and not added and not removed:
        return
    section = [
        f"{MARKER}{revision}",
        "# Принимаем только конкретные имена хостов из banks, payments и government.",
        "# Происхождение, исключения и лицензия описаны в docs/ru-direct.md.",
    ]
    for group, label in GROUPS.items():
        section.extend(["", f"# {label}", *(f"full:{host}" for host in groups[group])])
    temporary = target.with_suffix(".ru-direct.tmp")
    temporary.write_text(prefix + "\n".join(section) + "\n" + ("\n" + suffix if suffix else ""))
    temporary.replace(target)


if __name__ == "__main__":
    main()

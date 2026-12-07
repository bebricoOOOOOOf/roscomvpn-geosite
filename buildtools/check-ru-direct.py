#!/usr/bin/env python3
import json
import re
from pathlib import Path
from urllib.request import urlopen

DATA = Path(__file__).resolve().parents[1] / "data"
SOURCE = "https://raw.githubusercontent.com/kyoresuas/ru-direct/ad7cca340748ce21333334ffb7923c2322ade6a4"
MARKER = "# ru-direct ad7cca340748ce21333334ffb7923c2322ade6a4"
EXCLUDED = {
    "bankiros.ru",
    "crash.ant.sberbank.ru",
    "ext.clickstream.sberbank.ru",
    "gov.ru",
    "metrics.prom.third-party-app.sberdevices.ru",
    "pushmarketing.sberbank-tele.com",
    "rkn.gov.ru",
    "stat.online.sberbank.ru",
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


def main():
    source = set()
    for group in ("banks", "payments", "government"):
        with urlopen(f"{SOURCE}/config/services/{group}.json", timeout=15) as response:
            catalog = json.load(response)
        source.update(host for service in catalog["services"] for host in service["domains"])

    _, marker, section = (DATA / "category-ru").read_text().partition(MARKER)
    assert marker and EXCLUDED <= source
    # Блок itdoginfo автоматически дописывается сборкой после ручных записей.
    section = section.partition("# >>> AUTO:")[0]
    rules = [line for line in section.splitlines() if line and not line.startswith("#")]
    hosts = {rule.removeprefix("full:") for rule in rules}
    expected = source - EXCLUDED
    if hosts != expected:
        raise SystemExit(f"Пропуски: {sorted(expected - hosts)}. Лишнее: {sorted(hosts - expected)}")
    if len(hosts) != len(rules) or any(
        re.fullmatch(r"full:[a-z0-9-]+(?:\.[a-z0-9-]+)+", rule) is None for rule in rules
    ):
        raise SystemExit("Повтор или правило, отличное от точного имени хоста")

    for category in CONFLICT_CATEGORIES:
        category_rules = tuple(load_rules(category))
        conflicts = sorted(host for host in hosts if any(matches(host, *rule) for rule in category_rules))
        if conflicts:
            raise SystemExit(f"Пересечения с {category}: {', '.join(conflicts)}")
    print(f"Проверено {len(hosts)} точных имён. Пересечений с {len(CONFLICT_CATEGORIES)} категориями нет.")


if __name__ == "__main__":
    main()

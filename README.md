<div align="center">

<table width="100%">
<tr>
<td align="center"><a href="https://github.com/hydraponique/roscomvpn-geoip">RoscomVPN GeoIP</a></td>
<td align="center"><a href="https://github.com/bebricoOOOOOOf/roscomvpn-geosite"><b>🌐 RoscomVPN Geosite</b></a></td>
<td align="center"><a href="https://github.com/hydraponique/roscomvpn-routing">RoscomVPN Routing</a></td>
</tr>
<tr>
<td align="center"><img src="https://img.shields.io/github/downloads/hydraponique/roscomvpn-geoip/total.svg" alt="Downloads"> <img src="https://data.jsdelivr.com/v1/package/gh/hydraponique/roscomvpn-geoip/badge" alt="jsDelivr"></td>
<td align="center"><img src="https://img.shields.io/github/downloads/bebricoOOOOOOf/roscomvpn-geosite/total.svg" alt="Downloads"> <img src="https://data.jsdelivr.com/v1/package/gh/bebricoOOOOOOf/roscomvpn-geosite/badge" alt="jsDelivr"></td>
<td align="center"><img src="https://img.shields.io/github/stars/hydraponique/roscomvpn-routing.svg" alt="Stars"> <img src="https://img.shields.io/badge/Happ-blue.svg" alt="Happ"> <img src="https://img.shields.io/badge/Mihomo-grey.svg" alt="Mihomo"> <img src="https://img.shields.io/badge/Incy-darkgreen.svg" alt="Incy"></td>
</tr>
</table>

# 🌐 RoscomVPN Geosite

**Генерирует `geosite.dat` и рулсеты для Mihomo/sing-box**
**с категоризированными списками доменов для маршрутизации трафика РФ/РБ**

</div>

---

## 📥 Форматы и скачивание

<details open>
<summary><b>geosite.dat (V2Ray/Xray)</b></summary>

<table width="100%">
<thead><tr><th align="left">Источник</th><th align="left">Ссылка</th></tr></thead>
<tbody>
<tr><td>🔗 GitHub Releases</td><td><a href="https://github.com/bebricoOOOOOOf/roscomvpn-geosite/releases/latest/download/geosite.dat">geosite.dat</a> · <a href="https://github.com/bebricoOOOOOOf/roscomvpn-geosite/releases/latest/download/geosite.dat.sha256">SHA-256</a></td></tr>
<tr><td>⚡ jsDelivr CDN</td><td><a href="https://cdn.jsdelivr.net/gh/bebricoOOOOOOf/roscomvpn-geosite@release/geosite.dat">https://cdn.jsdelivr.net/gh/bebricoOOOOOOf/roscomvpn-geosite@release/geosite.dat</a></td></tr>
</tbody>
</table>

</details>

<details>
<summary><b>🔶 Mihomo (.mrs) и 🟣 sing-box (.srs)</b></summary>

<table width="100%">
<thead><tr><th align="left">Формат</th><th align="left">Шаблон ссылки</th></tr></thead>
<tbody>
<tr><td>🔶 Mihomo (.mrs)</td><td><code>https://cdn.jsdelivr.net/gh/bebricoOOOOOOf/roscomvpn-geosite@release/mihomo/{категория}.mrs</code> · <a href="https://github.com/bebricoOOOOOOf/roscomvpn-geosite/releases/latest/download/mihomo.tar.gz">все категории</a></td></tr>
<tr><td>🟣 sing-box (.srs)</td><td><code>https://cdn.jsdelivr.net/gh/bebricoOOOOOOf/roscomvpn-geosite@release/sing-box/{категория}.srs</code> · <a href="https://github.com/bebricoOOOOOOf/roscomvpn-geosite/releases/latest/download/sing-box.tar.gz">все категории</a></td></tr>
</tbody>
</table>

</details>

Форматы используют общие исходники, но правила в них могут совпадать по-разному. Сборка `.mrs` преобразует `keyword:` в доменный шаблон и пропускает `regexp:`. Сборка `.srs` сохраняет `keyword:` и `regexp:` как отдельные условия. Оба конвертера пропускают `include:`. [Правила преобразования](.github/workflows/build.yml).

---

## 📋 Категории

Подставляйте в URL точное имя файла из каталога [`data/`](data/). Категории описывают домены. Действие `direct`, `proxy` или `block` задаёт конфигурация клиента.

### 🇷🇺 Россия

<table width="100%">
<thead><tr><th align="left">Категория</th><th align="left">Описание</th><th align="left">Назначение</th></tr></thead>
<tbody>
<tr><td><code>whitelist</code></td><td>Белый список доменов</td><td>Набор для прямого подключения</td></tr>
<tr><td><code>category-ru</code></td><td>Российские домены и сервисы</td><td>Расширенный набор для прямого подключения</td></tr>
<tr><td><code>category-gov-ru</code></td><td>Российские федеральные и региональные госсайты</td><td>Отдельное правило для государственных ресурсов</td></tr>
<tr><td><code>category-geoblock-ru</code></td><td>Зарубежные сервисы с ограничениями для российских IP</td><td>Маршрутизация с российского сервера через зарубежный выход</td></tr>
</tbody>
</table>

### 🌍 Сервисы

<table width="100%">
<thead><tr><th align="left">Категория</th><th align="left">Описание</th><th align="left">Назначение</th></tr></thead>
<tbody>
<tr><td><code>apple</code></td><td>Apple сервисы</td><td>В direct, фикс пуш-уведомлений</td></tr>
<tr><td><code>google-play</code></td><td>Google Play</td><td>В proxy, ТСПУ</td></tr>
<tr><td><code>google-deepmind</code></td><td>Google DeepMind / AI</td><td>Серверная маршрутизация РУ сервер->Зарубеж</td></tr>
<tr><td><code>microsoft</code></td><td>Microsoft сервисы</td><td>В direct, экономия трафика, фикс пушей</td></tr>
<tr><td><code>github</code></td><td>GitHub</td><td>Proxy, Борьба с ТСПУ и банами РКН</td></tr>
<tr><td><code>telegram</code></td><td>Telegram</td><td>Proxy, Борьба с ТСПУ и банами РКН</td></tr>
<tr><td><code>youtube</code></td><td>YouTube</td><td>Proxy, Борьба с ТСПУ и банами РКН</td></tr>
<tr><td><code>twitch</code></td><td>Twitch</td><td>Общее правило для сервиса</td></tr>
<tr><td><code>twitch-ads</code></td><td>Отдельная группа доменов Twitch</td><td>Для отдельного маршрута ставьте выше общего правила Twitch</td></tr>
<tr><td><code>pinterest</code></td><td>Pinterest</td><td>Отдельное правило для сервиса</td></tr>
<tr><td><code>wechat</code></td><td>WeChat</td><td>Отдельное правило для сервиса</td></tr>
</tbody>
</table>

### 🎮 Игры

<table width="100%">
<thead><tr><th align="left">Категория</th><th align="left">Описание</th><th align="left">Назначение</th></tr></thead>
<tbody>
<tr><td><code>steam</code></td><td>Steam</td><td>В direct, экономия трафика, снижение пинга</td></tr>
<tr><td><code>epicgames</code></td><td>Epic Games Store</td><td>Отдельное правило для сервиса</td></tr>
<tr><td><code>origin</code></td><td>EA, Origin и игры EA</td><td>Отдельное правило для сервиса</td></tr>
<tr><td><code>riot</code></td><td>Riot Games (LoL, Valorant)</td><td>В direct, экономия трафика, снижение пинга</td></tr>
<tr><td><code>escapefromtarkov</code></td><td>Escape from Tarkov</td><td>В direct, нужен для входа в любой гео-аккаунт в игре</td></tr>
<tr><td><code>faceit</code></td><td>FaceIT</td><td>В direct, расширяет список доступных серверов сервиса</td></tr>
</tbody>
</table>

### ⚙️ Прочее

<table width="100%">
<thead><tr><th align="left">Категория</th><th align="left">Описание</th><th align="left">Назначение</th></tr></thead>
<tbody>
<tr><td><code>category-ads</code></td><td>Рекламные домены</td><td>В block, реклама в VK/Mail.Ru</td></tr>
<tr><td><code>win-spy</code></td><td>Домены телеметрии Windows</td><td>Правило блокировки</td></tr>
<tr><td><code>private</code></td><td>Локальные имена и доменные зоны</td><td>Правило для доменов внутренней сети</td></tr>
<tr><td><code>torrent</code></td><td>Торрент-трекеры и DHT</td><td>Блок, работает не на 100%</td></tr>
</tbody>
</table>

---

## 🛠 Использование с Xray/V2Ray

Установите опубликованный `geosite.dat` в каталог данных ядра. При использовании файла под отдельным именем, например `roscomvpn-geosite.dat`, укажите `ext:roscomvpn-geosite.dat:category-ru` в поле `domain`. Пример ниже предполагает, что выходы `block` и `direct` уже определены в конфигурации. Первое совпавшее правило имеет приоритет. [Справочник Xray по маршрутизации](https://xtls.github.io/en/config/routing.html#ruleobject).

```json
{
  "routing": {
    "rules": [
      {
        "type": "field",
        "domain": ["geosite:win-spy"],
        "outboundTag": "block"
      },
      {
        "type": "field",
        "domain": ["geosite:category-ru"],
        "outboundTag": "direct"
      }
    ]
  }
}
```

---

## 🔧 Инструменты сборки

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community) — компилятор `geosite.dat`. Workflow перед сборкой заменяет его набор доменов каталогом `data/` этого репозитория
- [Mihomo](https://github.com/MetaCubeX/mihomo) — конвертация в .mrs формат
- [sing-box](https://github.com/SagerNet/sing-box) v1.12.12 — компиляция в .srs формат
- `buildtools/deduplicate.py` — ручная дедупликация доменов через DNS-резолвинг и сверку с GeoIP

## 📅 Обновления

[Workflow сборки](.github/workflows/build.yml) задаёт расписание на 03:20 UTC, ручной запуск через **Run workflow** и запуск при push в `master` или `test`. Изменения только в `README.md`, `.gitignore`, `LICENSE` и `release/**` пропускают сборку по push. Фактический результат проверяйте в [истории запусков](https://github.com/bebricoOOOOOOf/roscomvpn-geosite/actions/workflows/build.yml).

| Исходная ветка | Куда попадает сборка |
|---|---|
| `master` | GitHub Releases, ветка `release`, каталог `release/` в `master` |
| `test` | Ветка `test-release`, каталог `release/` в `test` |

При сборке автораздел `data/category-ru` обновляется из списка `Russia/outside-raw.lst` проекта `itdoginfo/allow-domains`. Ручные записи добавляйте выше блока `# >>> AUTO:`. Если источник недоступен или проверка списка завершается ошибкой, сборка продолжает работу с исходным файлом. [Исходник категории](data/category-ru).

Механизм автоматического запуска обновления `roscomvpn-routing` в этом форке отключён.

## 🔗 Связанные проекты

- [Исходный RoscomVPN Geosite](https://github.com/hydraponique/roscomvpn-geosite) — апстрим этого форка

- [roscomvpn-geoip](https://github.com/hydraponique/roscomvpn-geoip) — IP-диапазоны
- [roscomvpn-routing](https://github.com/hydraponique/roscomvpn-routing) — готовые конфиги роутинга

---

<div align="center">

> **Ставь ⭐** и не пропусти регулярные обновления для поддержания актуальности списков и оптимальной производительности

##### USDT TRC20: TMu3N2ZjK5omJ7n3WAj5MNCSM5querBXsR

##### Спасибо Всем за поддержку!
###### Сделано с ❤️ к свободному интернету!

</div>

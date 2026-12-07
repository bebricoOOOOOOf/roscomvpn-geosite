# Домены российских сервисов из ru-direct

Снимок источника закреплён на коммите [ad7cca3](https://github.com/kyoresuas/ru-direct/tree/ad7cca340748ce21333334ffb7923c2322ade6a4/config/services). В `data/category-ru` добавлены 343 точных имени из полей `domains` файлов `banks.json`, `payments.json` и `government.json`. Изменения источника проходят через отдельную правку и просмотр diff. Для каждого имени используется `full:`, включая клиентский адрес Альфа-Банка на общей CDN `alfabank.gcdn.co`.

Из снимка пропущены `bankiros.ru` (агрегатор), `crash.ant.sberbank.ru`, `ext.clickstream.sberbank.ru`, `metrics.prom.third-party-app.sberdevices.ru`, `pushmarketing.sberbank-tele.com`, `stat.online.sberbank.ru` (сбор данных и маркетинг), `gov.ru` и `rkn.gov.ru` (без подтверждённой потребности приложений). Поля ASN, IP-сетей и Android-пакетов при импорте не используются.

Команда `python3 buildtools/check-ru-direct.py` сравнивает записи с исходным снимком и ищет конфликты с категориями блокировки и проксирования. Порядок правил проверяется отдельно в клиентской выдаче. Для отката изменений данных следует отменить коммит импорта и дождаться новой сборки и публикации зеркала.

## Лицензия источника

MIT License

Copyright (c) 2026

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

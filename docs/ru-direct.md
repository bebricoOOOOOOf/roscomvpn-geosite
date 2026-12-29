# Домены российских сервисов из ru-direct

Исходный снимок [ad7cca3](https://github.com/kyoresuas/ru-direct/tree/ad7cca340748ce21333334ffb7923c2322ade6a4/config/services) содержал 343 точных имени из полей `domains` файлов `banks.json`, `payments.json` и `government.json`. При каждой сборке workflow определяет текущий коммит upstream и читает все три файла из этого коммита. Актуальный SHA хранится в первой строке блока `# ru-direct …` в `data/category-ru`. Для каждого имени используется `full:`, включая клиентский адрес Альфа-Банка на общей CDN `alfabank.gcdn.co`. Снимок обновлён до [c76d95c](https://github.com/kyoresuas/ru-direct/tree/c76d95cf8a489797fcd3d656f7fa30bf7e639a4e/config/services): 622 имени, добавлено 286 и удалено 7 после сверки diff и пересечений с категориями блокировки и проксирования.

Из снимка пропущены `bankiros.ru` (агрегатор), `crash.ant.sberbank.ru`, `ext.clickstream.sberbank.ru`, `metrics.prom.third-party-app.sberdevices.ru`, `pushmarketing.sberbank-tele.com`, `stat.online.sberbank.ru` (сбор данных и маркетинг), `gov.ru` и `rkn.gov.ru` (без подтверждённой потребности приложений). Поля ASN, IP-сетей и Android-пакетов при импорте не используются.

`tracker-api.my.com` тоже исключён. Для него в Happ действует отдельное правило блокировки.

Команда `python3 buildtools/check-ru-direct.py` сверяет записи с закреплённым снимком. С флагом `--refresh` она запрашивает новый снимок и применяет изменения после проверки формата имён, конфликтов с категориями проксирования и блокировки, а также размера изменений. При ошибке источника, конфликте или суммарно более 25 новых и удалённых имён workflow оставляет последний сохранённый снимок и публикует предупреждение. Принятый снимок сохраняется в ветке сборки вместе с артефактами.

Если upstream накопил больше 25 изменений и их нужно принять, вручную сверьте полный diff имён (`--refresh` без флага покажет количество и отказ), проверьте пересечения и запустите `python3 buildtools/check-ru-direct.py --refresh --accept-large`. Флаг действует только при ручном запуске: workflow его не передаёт и по-прежнему принимает автоматически не более 25 изменений за сборку. Ручной префикс `data/category-ru` и блок `# >>> AUTO:` при обновлении сохраняются.

Порядок правил проверяется отдельно в клиентской выдаче. Для отката сначала отключите шаг обновления и восстановите предыдущий блок `ru-direct` из Git. После этого выполните сборку и сверку зеркала. Если нужно исключить один домен, добавьте его в `EXCLUDED` перед следующей сборкой.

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

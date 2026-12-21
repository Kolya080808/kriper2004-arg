# Видео 12. Боковые видео и ветки

Здесь собраны ролики и записи, которые примыкают к основной цепочке 1–7 и live-стримам, но не являются её шагами: тизер Krutoi2006, Esperanto-пост, старое видео 2022 года, перезаливы и короткие эфиры, ролики Viktor, `DIVINASTI`, fan-recap Walterino, любительские записи и недоступные/ложные ветки. Все времена — UTC.

## Krutoi2006 `OtMGZtZX22w` («0\n1»)

Опубликован 2026-12-18 00:01 UTC на канале `@krutoixs`/`krutoi2006`. Это отдельный тизер, а не восьмое видео цепочки.

- Base64-фрагменты из комментариев: `TFhZ|TWE0|NWty|TUU=` → `TFhZTWE0NWtyTUU=` → `LXYMa45krME`.
- Описание после decimal→ASCII и шифра Виженера с ключом `LXYMAKRME`: `EXSPECTATE CONTINUATIONEM A KRIPER2004. HOC MENSE ERIT` — «Ожидайте продолжения от kriper2004. Оно будет в этом месяце».
- В кадрах: бинарный код «СМОТРИ НА ДОМ» (CP1251), подпись «ГДЕ ЕДИНИЦЫ — ТАМ ЧИСЛА ©», красный код 8×5 (читается как `1.2.6`), кадры Цезаря −3 → «ВЕРСИЯ 1.2.6 ПОМНИТ ТЕБЯ», спектрограмма со скрытыми глифами.
- Ключа, `p/q`, шифротекста или нового ID там нет; единственная ID-строка — уже известный `LXYMa45krME`.

![Схема Vigenère и кодов ролика Krutoi2006](images/08-side-branches/05-vigenere-and-codes-scheme.png)

*Схема ролика `OtMGZtZX22w`: Виженер с ключом `LXYMAKRME`, коды `1.2.6` и цепочка фрагментов → `LXYMa45krME`.*

![Обложка Krutoi2006](images/08-side-branches/01-krutoi-cover.png)

*Обложка ролика Krutoi2006 `OtMGZtZX22w`.*

## Esperanto-пост Krutoi

Пост `UgkxiwUphleH01I_zw1Jx1gg5-6PFczoPFEp` (2026-12-18 ~16:53 UTC): 3331 символ = 79 повторов 42-символьной фразы `atendu la duan parton de la rivereto poste` («жди вторую часть стрима позже»). Четыре аномалии (пропуск, лишнее `posteate`, лишний перенос, вставка `@LXYMa45krME`); A1Z26 длин `6,9,1,12` даёт спекулятивное `FAIL`. Ключа/ранга/ссылки нет — вероятно, промо стрима или копипаст-шум.

![Аномалии Esperanto-поста](images/08-side-branches/10-esperanto-post-anomalies.png)

*Esperanto-пост: 79 повторов фразы и 4 аномалии; трактовка `FAIL` — спекулятивная.*

## Код/скрипты решения

- [`scripts/solutions/12-side-videos/krutoi_decode.py`](../scripts/solutions/12-side-videos/krutoi_decode.py) — склеивает Base64-фрагменты `OtMGZtZX22w` в `LXYMa45krME` и расшифровывает описание Виженером с ключом `LXYMAKRME` → `EXSPECTATE CONTINUATIONEM A KRIPER2004. HOC MENSE ERIT`.

```bash
python3 scripts/solutions/12-side-videos/krutoi_decode.py
# base64 decode: LXYMa45krME
# vigenere: EXSPECTATE CONTINUATIONEM A KRIPER2004. HOC MENSE ERIT
```

Для остальных боковых видео/записей отдельных скриптов решения нет: они проверялись поиском маркера/PEM и OCR; для проверки найденного ключа используйте [`scripts/solutions/8-live-stream-top-10000-private-keys/card_key_check.py`](../scripts/solutions/8-live-stream-top-10000-private-keys/card_key_check.py) и [`scripts/solutions/7-konec/rsa_check.py`](../scripts/solutions/7-konec/rsa_check.py).

## Старое видео канала и перезаливы

- **`tOzczJ_aCw0`** — старое публичное видео канала kriper2004 «Типичный компьютерный урок для пенсионеров» (09.09.2022, 507 с). В нём рабочий стол с сайтом `computerhelp24.ru` (без `k`), подписью «Доронин Сергей» и датой 02.09.2013; OCR 507 кадров не нашёл ссылок на RDP, `nA`, ключи или «8-е видео». 11-символьные имена файлов на рабочем столе — старые файлы 2013 года (`LfI4dIRk5wA` и др.), не YouTube ID.

![Старое видео tOzczJ_aCw0: урок 2013 года](images/13-theories-evidence/10-tOzczJ-old-lessons-2013.png)

*Кадр старого видео `tOzczJ_aCw0` с рабочим столом и сайтом `computerhelp24.ru`.*

- **`V2pDfgASIMM`** — запись «последняя 1000 ключей» (2:27:38): в конце показан ранг `1 МЕСТО` и карточка ключа №1 с префиксом `MIICdw…AoGBAJyz/3fOiWdKvgr/…` (модуль `9cb3ff77…`). Это тот же ключ, что DVR-сегмент `42526` и публикация в Telegram; он **не целевой**.
- **`kkZn`** (4 части `9E6hYOl83Tk`, `NTenMpH5D8w`, `vuuQz9mSX80`, `esJ9fJj4vYk`, суммарно 752 с, ~10:58:33–11:11:05 UTC), **записи лена** (`I1YYSON6ycg`, `jOiphEDjEG4`), **MSTAR** `Vc_mvOPjlYs` («kriper 2004 последний ключ запись стрима арг», 543 с), **`AhoUdxatJVk`**, **`TRR6lrIMDCI`** — перезаливы/записи финала старого стрима. Выборочный OCR цели там не показал; в `kkZn` ч4 виден рабочий стол и Блокнот, но полный текст читается только в исходном коротком эфире `khuZ5192zgI` (см. [видео 8](8-live-stream-top-10000-private-keys.md)).
- **`TRR6lrIMDCI`** (Ye1of / `@SOSATHYI`) — публичный VOD, любительская запись/реакция 19.12 11:44:19 UTC на финал «Топ 666» (#10–#1) и хвост (рабочий стол/Блокнот/`komputerhelp24.ru`); это не запись `RXC`. 360p/720p, ~180 OCR-кадров; ключей/маркера нет.

![Короткие стримы и hjYfLfSo82M](images/14-latest-findings/04-short-streams-and-hjYfLfSo82M.png)

*Wayback-метаданные `imhX-H3876g` и `xamLhIfYOjQ`, их статус «Private video», и окно `hjYfLfSo82M`.*

## Короткие эфиры и зеркала

- **`khuZ5192zgI`** (413 с, старт 11:12:51 UTC 19.12) — короткий эфир канала «Доронин Сергей» с названием из пробелов; запись рабочего стола/Блокнота; сейчас Private, но сохранилась как `unnamed.mkv` в archive.org `LXYMa45krME`. Полный текст Блокнота читается именно здесь (см. [видео 8](8-live-stream-top-10000-private-keys.md)). Публичное зеркало `yftQWG1Tbro` (Vaentozz, 413 с) новых данных не несёт; `s6X-CpiIteY` (sharpstring2, 413 с) сейчас private.
- **`imhX-H3876g`** (304 с, 11:29:11–11:34:16 UTC 19.12) — сейчас `Private video`, содержимое не восстановлено. Wayback-снимок 11:35:53 UTC: заголовок из 100×U+3164, 1268 просмотров, 70 лайков. По времени совпадает с чатом о PowerShell/`start_stream.vbs` (11:28–11:30 UTC), но кадрами/аудио не подтверждено.
- **`xamLhIfYOjQ`** — сейчас `Private video`; старт 11:37:04 UTC 19.12; снимок 11:38:58 UTC — live, 164 просмотра, 19 лайков, жалобы на лаг; длительность/конец неизвестны.
- **`Rj69zWFsj1c`** (Samara 120%) — сейчас `Video unavailable` (метаданные ещё отдаются): загружено 19.12 13:01:58 UTC, 5:53:38 (21 218 с); в описании времена самарские (UTC+4), это личная запись фрагментов основного стрима 18.12 11:22–15:41 UTC и 19.12 07:42–09:11 UTC, не `imhX`/`xamL`. Зеркал и снимков нет.

![Новый короткий эфир khuZ5192zgI](images/11-osint-infra/06-osint-short-stream-khuZ5192zgI.png)

*Короткий эфир `khuZ5192zgI` (413 с, 11:12:51 UTC) на переименованном канале: обложка и метаданные.*

## Ролики Viktor

Три публичных VOD канала Viktor (`UCSDzC-ylGvmN44t7oXgWIGQ`, загрузки 19.12 12:10–12:14 UTC), заголовки из U+3164, описания «(это запись стрима)», длительности 413/296/38 с:

- **`3ERS7DaTz78`** — 38 с, клип «Михаил Круг — Фраер»; не слив ПК, ключей/ID нет.
- **`s9OUharQ4Vo`** — 296 с, статичный Блокнот «кто играет в игры»; ключей/ID нет.
- **`5cu3rYs6GtE`** — 413 с, запись экрана ПК: рабочий стол/Блокнот Доронина, приветствие «Привет зрители / меня зовут Доронин Сергей… Я создатель и технический администратор сайта komputerhelp24.ru», Firefox/Яндекс/РБК от 19.12.2026, 4 видимых 11-символьных ID-иконки. В проверенных кадрах **нет** `cmd`, PowerShell/`start_stream.ps1`/`start_stream.vbs`, `ffmpeg`, папок «Людмила»/«Кипр 2004», паролей, ключей и ссылок; утверждения 2ch о PowerShell/`Admin`/5 ID не подтверждены. 413 с совпадает с `khuZ5192zgI`.

## `DIVINASTI` (`WqhIdpUKxsw`)

Неофициальное видео канала `BBNNmmkkJJnnQQ!` (`UCLQohlYIwmmdaIfdr2JDirg`, 1 подписчик, 1 видео, 600 с, опубликовано 19.12 03:15:34 UTC). Заголовок hex `444956494E41535449` = `DIVINASTI`; описание с Base64 `RElWSU5BU1RJ`, строками «запись 7 найдена в доме…», 12-символьными строками и морзянкой `DOMUS TE EXPECTAT`. OCR кадров: «ШИФР 2», «СМЕНА 285», «ключ: УБОРЩИК», «20.07.2027»; сюжет — самостоятельный русскоязычный ARG-пазл («ЗАПИСЬ 7», «ключ не в шифре, ключ в том, кто убирает», 11 строк → `КЛЮЧУБОРЩИК` → `УБОРЩИК`, «СМЕНА 285 ПРИНЯТА… теперь ты уборщик»). Ссылок на Крипера/Доронина/`komputerhelp24`/`cicada204`, ключей, паролей и URL в контенте нет. **Статус:** сторонний пазл/ларп, связь с `RXC3l0hbegs`/`nA` не доказана; как официальное видео не подтверждено.

## Fan-recap Walterino и сторонние записи

- **`Lgnzo6_wCFQ`** — сторонний fan-recap Walterino (26:51, загружен 20.12 08:47:34 UTC), не официальный источник; подробный разбор — в [видео 11](11-lgnzo6-wcfq-walterino-recap.md).
- **`mNodkecadOo`** (Walterino, 19.12 ~17:23 UTC) — fan-recap/теория 14:59, не запись; в репозиторий не переносился.
- **`l09KFE6wTNU`** (Fleftop, 19.12 15:06:58 UTC) — fan-разбор старой цепочки/финала 7:44, не запись `RXC`.
- **`hjYfLfSo82M`** (Samara 120%, 1:37:02, публичный, 1080p60, загружен 19.12 23:20:06 UTC) — фрагмент эфира `station 20-04` за **19.12 21:37:15–23:14:17 UTC** (в заголовке UTC+2: 23:37–01:14; поправка подтверждена совпадением радио-HUD, строки `CM+VXz…` и заглушки 23:00:32). Включает длинный тикер 3816→2860 байт и синий терминал; использовался для сверки с DVR и `Lgnzo6_wCFQ`.
- **`5Xk75fgqY_U`** (spiceman, 3:56, загружен 19.12 15:14:42 UTC) — ранний фрагмент «station 20-04» до окна 19:45–20:25.
- **`k3qctyZRwCE`** (MSTAR, 18:39, загружен 19.12 17:24:01 UTC) — «лагающая запись стрима station 20-04 в качестве 480p» до окна 19:45–20:25.
- **`c1jD0bp-2jM`** (mrzarlika, 1:36, загружен 19.12 16:39:43 UTC) — ранняя запись экрана стрима (`СЕКТОР`/`DS?`, `13.10.2010 13:59:13`, таблица/координаты) до тикера.
- **`yftQWG1Tbro`** (Vaentozz, 413 с) — публичное зеркало `khuZ5192zgI`; новых данных не несёт. `s6X-CpiIteY` — private.
- **Прочие ложные/побочные ветки:** старый ролик 2021 года с иероглифами `ta4fz07gVEs`, пародийный Twitch `larper20042`, `@LarpLXYMa45krME`, `@IdJdtwoke871` («LXYMa45krME is 204»), `gdULLet1Scg` («DO NOT DECODE THIS»), `2PyMu5-wv7c`, `e9K6pGDyZFw` (ребус `omega larper2004`), `6nK3ZpCw5Tr`, `3SUkL9e20Yb`, `5d4Rg6j2G7r`, WAV-спектрограммы из Telegram — всё проверено отрицательно (см. [`appendix/08-unconfirmed-theories-and-leads.md`](appendix/08-unconfirmed-theories-and-leads.md), [`appendix/10-theories-factcheck.md`](appendix/10-theories-factcheck.md)). На канале также были посты `@LarpLXYMa45krME` (`ZlERKXtVqhU` — «Топ 2004 самых самых неправильных ключей»), фейковый канал с `gdULLet1Scg`, `golem4002` (`nrIjZrI1bRU`).

![Пародийный Twitch larper20042](images/08-side-branches/09-larper20042-fake-twitch.png)

*Twitch-канал `larper20042` — пародия/фейк; не является официальным источником.*

## Теории, слухи и опровергнутое по боковым веткам

- **«`OtMGZtZX22w` — восьмое видео цепочки/новый ключ»** — `опровергнуто`: отдельный тизер Krutoi2006, единственная ID-строка — уже известный `LXYMa45krME`; RSA-ключа/`p/q`/нового ID нет, текст `EXSPECTATE CONTINUATIONEM A KRIPER2004. HOC MENSE ERIT` — промо.
- **«Esperanto-пост содержит ключ/`FAIL`»** — `не подтверждено`: 3331 символ = 79 повторов фразы `atendu la duan parton de la rivereto poste` с 4 аномалиями; A1Z26 `6,9,1,12` → `FAIL` — спекулятивная трактовка, ключа/ранга/ссылки нет.
- **«Старое видео `tOzczJ_aCw0` (2022) содержит скрытые ID/ключи»** — `опровергнуто`: «Типичный компьютерный урок для пенсионеров» (09.09.2022, 507 с), OCR 507 кадров не нашёл ссылок на RDP/`nA`/ключи/«8-е видео»; 11-символьные имена файлов `LfI4dIRk5wA` и др. — старые файлы 2013 года, не YouTube-ID.
- **«Короткий эфир `khuZ5192zgI` / `unnamed.mkv` содержат ключ или PowerShell»** — `опровергнуто`: полный текст Блокнота читается именно в `khuZ5192zgI`/`unnamed.mkv`, но это приветствие Доронина и сохранение `Новый Текстовый Документ.txt`; PowerShell/`start_stream.vbs`/ключей/новых ID в проверенных кадрах нет, аудио — тишина.
- **«`imhX-H3876g`, `xamLhIfYOjQ`, `Rj69zWFsj1c` — скрытые ключи»** — `не подтверждено`/`тупик`: `imhX`/`xamL` сейчас Private, содержимое не восстановлено (есть только Wayback-метаданные/совпадение по времени с чатом о PowerShell, не подтверждено кадрами); `Rj69zWFsj1c` — личная запись Samara 120% фрагментов старого стрима, не `imhX`/`xamL`.
- **«Перезаливы/записи `V2pDfgASIMM`, `kkZn`, лена, MSTAR, `AhoUdxatJVk`, `TRR6lrIMDCI` содержат целевой ключ»** — `опровергнуто`/`не подтверждено`: `V2pDfgASIMM` показывает ключ №1 `9cb3ff77…` (не цель); в `kkZn` ч4 виден рабочий стол/Блокнот, полный текст только в `khuZ5192zgI`; выборочный OCR `Aho`/`TRR6`/MSTAR/лены цели не показал; `TRR6` — любительская запись/реакция на финал «Топ 666», не запись `RXC`.
- **«Ролики Viktor — слив ПК Доронина с `start_stream.ps1`/`Admin`/5 ID и папками „Людмила“/„Кипр 2004“»** — `не подтверждено`/частично `опровергнуто`: `3ERS7DaTz78` — 38 с, песня «Михаил Круг — Фраер»; `s9OUharQ4Vo` — 296 с, статичный Блокнот; `5cu3rYs6GtE` — 413 с, рабочий стол/Блокнот Доронина, Firefox/Яндекс/РБК, 4 видимых ID-иконки; PowerShell/`.ps1`/`.vbs`/`ffmpeg`/папок/паролей/ключей в проверенных кадрах нет.
- **«`DIVINASTI` (`WqhIdpUKxsw`) — официальное видео/связано с `RXC3l0hbegs`/`nA`»** — `не подтверждено`: неофициальный канал `BBNNmmkkJJnnQQ!` (1 подписчик, 600 с), самостоятельный русскоязычный ARG-пазл «ЗАПИСЬ 7»/«СМЕНА 285»/«УБОРЩИК»/`20.07.2027`/морзе `DOMUS TE EXPECTAT`; ссылок на Крипера/Доронина/`komputerhelp24`/`cicada204`, ключей/паролей/URL в контенте нет; полный аудио/видео разбор не завершён.
- **«`hjYfLfSo82M` покрывает 19:37–21:14 UTC»** — `опровергнуто` (поправка): окно на самом деле **19.12 21:37:15–23:14:17 UTC** (в заголовке UTC+2), подтверждено совпадением радио-HUD/строки `CM+VXz…`/заглушки 23:00:32; включает длинный тикер и синий терминал.
- **«Fan-recap Walterino `Lgnzo6_wCFQ` — официальный источник»** — `опровергнуто`: сторонний обзор Walterino, только вторичный указатель на окна `RXC3l0hbegs` (см. [видео 11](11-lgnzo6-wcfq-walterino-recap.md)).
- **«Пародийные каналы/ролики (`larper20042`, `@LarpLXYMa45krME`, `@IdJdtwoke871`, `gdULLet1Scg`, `2PyMu5-wv7c`, `e9K6pGDyZFw`, `6nK3ZpCw5Tr`, `3SUkL9e20Yb`, `5d4Rg6j2G7r`, WAV из Telegram, `ta4fz07gVEs`, `golem4002` и др.) — официальные подсказки»** — `фольклор-троллинг`/`тупик`: проверены отрицательно, ключей/маркера/`nA` нет; `e9K6pGDyZFw` — ребус `omega larper2004` (39.554 с), не шифр; `ta4fz07gVEs` — старый ролик 2021 года.

## Что остаётся открытым

- **Целевой маркер `AoGBAKICratUsY89t+4A`, `nA` и приватный ключ не найдены** ни в одном боковом видео/перезаливе.
- **Неполный разбор:** `DIVINASTI` (полное аудио/видео), ролики Viktor (296/38 с и оставшиеся кадры 413 с), `kkZn` ч1–ч4, лена, MSTAR, `TRR6lrIMDCI`, `AhoUdxatJVk` — проверены выборочно; при появлении новых записей/окон — проверить маркером/PEM.
- **Приватные короткие эфиры `imhX-H3876g` и `xamLhIfYOjQ`:** содержимое не восстановлено; если появятся зеркала/архив — проверить кадры/аудио.
- **Старые файлы/каналы рабочего стола** (`LfI4dIRk5wA`, `@Pd4gKJe2f0k`, `@YpoLAKGIA4s`, `golem4002` и др.): не дали ключа/новых ID; возможна только OSINT-связь.
- **Архив/записи:** полная запись `LXYMa45krME` 4.25 ГБ проверена в финале (цели нет), но не покадрово целиком.

## Итог по ветке

- Ни в одном из боковых видео/перезаливов не найден целевой маркер `AoGBAKICratUsY89t+4A`, `nA` или приватный ключ.
- `OtMGZtZX22w` и Esperanto-пост — промо/тизеры; `tOzczJ_aCw0` — старое видео 2022 года для OSINT-связи; Viktor-ролики и `khuZ5192zgI` — записи экрана без ключей; `DIVINASTI` — сторонний пазл; fan-recap Walterino — вторичный указатель на окна `RXC3l0hbegs`.
- Подробные приложения: [`appendix/03-media-audio-side-branches.md`](appendix/03-media-audio-side-branches.md) (Krutoi, Esperanto, медиа/аудио), [`appendix/04-osint-and-community.md`](appendix/04-osint-and-community.md), [`appendix/08-unconfirmed-theories-and-leads.md`](appendix/08-unconfirmed-theories-and-leads.md), [`appendix/09-latest-leads-and-theories.md`](appendix/09-latest-leads-and-theories.md), [`appendix/10-theories-factcheck.md`](appendix/10-theories-factcheck.md), [`appendix/13-evidence-and-recordings.md`](appendix/13-evidence-and-recordings.md) (таблица записей), [`appendix/00-video-dossiers.md`](appendix/00-video-dossiers.md), [`README.md`](README.md).

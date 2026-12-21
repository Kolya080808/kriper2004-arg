# Видео 9. Новый live-стрим `RXC3l0hbegs` — «station 20-04»

Ночной live-стрим канала «Доронин Сергей» (`@LXYMa45krME`, `UCgSy9yT3Hwvp-3YWLoG09Qw`), стартовавший 19.12.2026 15:00:40 UTC. Описание пустое, категория Comedy, `isLiveDvrEnabled=true`; HLS/DASH-манифестов не было, зато были `streamingData.adaptiveFormats` (itag 136/134/140 и др.) и `serverAbrStreamingUrl`. В Wayback сохранился снимок 16:52:14 UTC с title `station 20-04`. Это не VOD и не восьмой ролик цепочки, а отдельный эфир, который шёл параллельно с веткой сайта `komputerhelp24.ru` и «ключом потока» Minecraft.

![Стрим station 20-04: статус и метаданные](../images/13-theories-evidence/11-station-20-04-status-0050.png)

*Стрим `RXC3l0hbegs` («station 20-04»): статус и метаданные на раннем срезе.*

## Доступ к DVR и объём записи

- Без свежего POT googlevideo отдавал 403/TLS `unexpected eof`; со свежим POT локального bgutil (`content_binding=RXC3l0hbegs`), решённым `n`-challenge (EJS) и параметром `&sq=<seq>` сегменты itag 136 (720p) и 140 (аудио) отдаются с кодом 200/206.
- Склеено ~6,1 ГБ сегментов: `audio_all/` ~28 759 файлов (15:00–07:00 UTC), `video160_all/` ~28 779, `vseg/` 1651 сегмент 720p за 19:40–20:35 (склеенный клип `win_1940_2035.mp4`, 3302 с), `v136_keys/` 1504 PEM-экрана, `v136_B/` окно 21:18–22:32, `v136_dial/` 856 dial-экранов (OCR завершён только для 8/856), выборочные окна `v136_0110`, `v136_2021`, `v136_new`, `tail160_*`.
- Позже публичный фрагмент эфира `hjYfLfSo82M` (Samara 120%, 1:37:02, окно 19.12 21:37:15–23:14:17 UTC) подтвердил длинный тикер и синий терминал; fan-recap Walterino `Lgnzo6_wCFQ` помог найти короткие окна 21:18–22:32 UTC (см. [видео 11](11-lgnzo6-wcfq-walterino-recap.md)).

![DVR-покрытие и полный тикер](../images/15-dvr-and-site-update/01-dvr-coverage-and-ticker.png)

*Покрытие DVR (~6,1 ГБ, склеенные клипы, отрицательные окна) и параметры полного Base64-тикера 22:10–22:20 UTC: 3816 символов → 2860 байт случайного блоба; внизу — кадры `CAM-G4` и «И не уходи.».*

## Таймлайн и содержимое

| Время (UTC) | Что на экране/в эфире |
|---|---|
| 15:00–18:53 | Тёмный HUD **«СЕКТОР»**: таблица меняющихся данных — IP (`147.45.199.32:3389`, `122.208.166.181`, `126.219.102.197`, `178.211.134.143`, `125.189.244.154`, `137.195.175.162` и др.), координаты (`-10.68678+114.30866`, `+23.18224 −160.33019`), даты/время (`13.10.2010 12:41:49 UTC`, `14.10.2010`, `15.10.2010`, `15.10.2010 22:44–23:05 UTC`), UUID и SHA-256-подобные ID (`#000514`, `#002390`, `#002396`, `#002397`, `#002398`, `E8977F3F67D7BA7D51E9F710EB32EBCD`, `DACBD76456EA4945…`, `DCSFDE7736464FE731CEBC6688316DE`), коды станций (`KH2-872`, `MZ4-846`, `ZL4-748`, `VU5-433` и др.). Режимы `BASE64/UTF-8` (журналы `OPEN/OUT/IN/DUP/STOP`, ID `4862715`/`5133964`, футеры `XGC2-V94C9`, `DB63-L4849`) и `MAX`. |
| 18:29:35, 18:34:29, 18:53:21 | Три PEM-кадра: `LG6-208`, `VU5-433`, `6HI-364` — валидные RSA-1024 PKCS#8, но не `nA` (`gcd=1`, OAEP к `rsa-end.txt` не проходит). |
| ~19:47 → ночь | Зацикленная 3D-анимация «радио → кейс с наушниками → голова в наушниках» с периодическими яркими/радио-экранами и Base64-тикерами. |
| 19:40:08 | RDP-кандидат `AAB-324 / PCHKHNYM` (окно «СУБ / YRK-62», «проверил вход 147.45.199.32:3389»); вход не проверен — RDP лежит. |
| 19:40:48 | PEM `#002397` (sq 8404, экран ~1.7–2.0 с): валидный RSA-1024 PKCS#8, Base64-префикс `AoGBAJvKbhHC9dqeX9Vj…`, modulus `9bca6e11c2f5da9e…`; `n ≠ nA`, `gcd=1`, OAEP не расшифровывает. Четвёртый отдельный ключ-обманка. |
| 19:43–20:25 | Нижний Base64-тикер как **видеооверлей** (y≈647–689 px): точные строки и декод — в таблице ниже; в 20:04:36–20:04:50 (отметка 5:04) нижняя полоса чёрная, на экране 3D-голова, в аудио скрытого Base64 нет. |
| 20.12 08:14–10:43 | Новые тикеры и экраны: `MTQ3LjQ1LjE5OS4zMjoyNTU2NQ==` → `147.45.199.32:25565` (08:14); `aHR0cHM6Ly90Lm1lL2ZhbWVsZXNzbmVzcw==` → `https://t.me/famelessness` (08:22:22–43); «Доброе утро. Доставка успешна. Ожидаем дальнейших исследований research.» (08:20:30–21:02); «Не имеет отношения к сайтам, только поток.» (08:32:24–33:06); случайные бинарные токены (`6fbdef98…006a7` 32 Б в 09:25, ~65 Б `ea330451…` в 09:27, 36 Б + `Pw==`/`Pz8=` в 09:32); три фальшивых PEM `MIIkt…`/`MII2e…`/`MIIn…` (09:26:40–59, без PKCS#8); `CAM-G4` (09:30–09:50, 10:23, 10:42:36–45); `0Jgg0L3QtSDRg9GF0L7QtODQuLg==` → **«И не уходи.»** (10:43:05–19). |
| 21:18–22:31 | Окна, восстановленные по 720p `v136_B`: 21:18:40–56 случайный 31-байтный токен `Vv+oCqk…`; 21:19:32–50 повтор `MjA0` → `204`; 21:28:22–48 «Доставлено на станцию: Супер суп из процессоров»; 21:33:00–28 «Доставлено на станцию: Волшебный суп из окурков»; 21:36:46–21:40:06 повтор `QWxwaGEg` → `Alpha`; плашки «ВХОДЯЩАЯ ПЕРЕДАЧА» (21:38:08), «• остался год» (21:38:36), «• доставка запланирована на 21.12» (21:39:10); 21:41:32–50 «Требуется развлечение.»; 21:53:26–40 «Почтовый ящик пуст.»; 21:59:28–52 «Попробуйте оторваться на рекламу. Расположение места сервера: Кира.». Точные Base64-строки — в [`../09-latest-leads-and-theories.md`](../09-latest-leads-and-theories.md) и [`../13-evidence-and-recordings.md`](../13-evidence-and-recordings.md). |
| 22:09:58–22:20:16 | **Полный длинный Base64-тикер:** 3816 символов → **2860 байт** равномерного случайного блоба (H=7.931, χ²=267.7, z=0.56, IC=0.00392, все 256 значений байт; SHA-256 строки `4dd9b012…`, бинарника `505a7c35…`). Никаких магии/сжатия/UTF-8/PEM/`nA`/маркеров/ключевых слов; перебраны 64/65 сдвигов алфавита Base64, ROT13/47, 256 байт-сдвигов и single-byte XOR, repeating-key с 50+ ключами, AES/RC4/ChaCha20, повторный Base64/реверс/распаковка — отрицательно. Прежняя оценка «1297 символов» — OCR-суффикс с дрейфом. |
| 22:12–22:23 | Радио-HUD `4625.00 кГц / ПРИЁМ / 44.1 кГц / шкала 500–5000`; в аудио — buzzer ~150.7 Гц (цикл 2.5 с), DTMF 0 событий, морзе нет; 4625 Гц — только надпись (сюжетная отсылка к УВБ-76). |
| 22:29:46–22:31:10 | 256-символьный Base64-токен `Bnmc/1g6…` → 190 байт высокоэнтропийного блоба (H≈6.856, 128 уникальных байт, не UTF-8, без магии/PEM/маркеров) и радио-фраза «Я принимаю заявки на песни, на данный момент, которая здесь звучит, выдержана именно в этом стиле.». |
| 22:31:14.9–22:32:50.4 | **Синий терминал** (фон RGB (0,35,116), нижние 96 px чёрные, белый пиксельный шрифт, курсор 24×30 px): `?` → `Нет` → `Да` → `Нет` → `Нет` → `Да`. На него попадает `timecode 7:32` = 22:32:40.00 (в этот момент видны `? / Нет / Да / Нет`, курсор OFF). `timecode 7:23` = 22:23:40 — конец/затухание радио-HUD. Скринов/ключей/`nA` на экране нет; вероятно, интерактивный чат-бот (всего 4 появления: 21:35 «> ты ещё тут?», 21:42 «> и что?», 22:26 «> ???», 22:31 полный экран). |
| 22:00, 22:25, 22:59–23:11, 06:08–06:44 | Заглушки `Stream unavailable / Stream suspended for policy violations` (кратковременные сбои). |
| 08:20–10:43 (20.12) | Новые тикеры: «Доброе утро. Доставка успешна. Ожидаем дальнейших исследований research.» (08:20:30–21:02); `aHR0cHM6Ly90Lm1lL2ZhbWVsZXNzbmVzcw==` → `https://t.me/famelessness` (08:22:22–43); «Не имеет отношения к сайтам, только поток.» (08:32:24–33:06). 09:25–09:33 — случайные бинарные токены; 09:26:40–59 — «Место 2006/2005/2004» и три **фальшивых PEM** (`MIIkt…`, `MII2e…`, `MIIn…`, без `MIIC`/`AoGBA`/PKCS#8-префикса). 09:30–09:50 и 10:23 — экраны `CAM-G4` (`04`, часы). **10:42:36–45 — `CAM-G4`**; **10:43:05–19 — тикер `0Jgg0L3QtSDRg9GF0L7QtODQuLg==` → «И не уходи.»**. |
| 01:09–01:13, 20:20–20:23 | Полные 720p-окна проверены отрицательно: только 3D-анимация/известные тикеры, ключей/`nA`/маркеров нет. |
| 15:00–19:40 | Проверены все 1504 PEM-экрана: только известные ключи-обманки и строки `RSA-1024 65537 PKCS#8 PEM`, целевого маркера нет. Остаток — OCR 856 dial-экранов (сделано 8/856). |

### Точные Base64-сообщения нижнего тикера (19:40–20:35 UTC)

| Время UTC | Base64 (точная строка) | Декод |
|---|---|---|
| 19:43:24–48 | `0JDQutGC0LjQstCw0YbQuNGPINGC0LXRgdGC0LjRgNC+0LLRidC40LrQsNC80Lgg0LrQvtC80L/RjNGO0YLQtdGA0LAg0YPRgdC/0LXRiNC90LAu` | Активация тестировщиками компьютера успешна. |
| 19:49:28–50:00 | `0JLQvtGB0YHRgtCw0L3QvtCy0LvQtdC90LjQtSDRgdGC0LDQvdGG0LjQuSDQv9GA0L7QuNC30L7QudC00LXRgiDQsiDQsdC70LjQttCw0LnRiNC10LUg0LLRgNC10LzRjy4g0JrQvtC0IDIwNC4=` | Восстановление станций произойдет в ближайшее время. Код 204. |
| 19:50:18–28 | `MS4yLjY=` | `1.2.6` |
| 20:17:52–20:18:26, 20:20:04–16 | `MTQ3LjQ1LjE5OS4zMjoyNTU2NQ==` | `147.45.199.32:25565` |
| 20:22:06–20:23:38 | `0JjRgdC/0L7Qu9GM0LfRg9C50YLQtSDQutC70Y7RhyDQv9C+0YLQvtC60LAg0LTQu9GPINCw0LrRgtC40LLQsNGG0LjQuC4=` | Используйте ключ потока для активации. |
| 08:22:22–43 (20.12) | `aHR0cHM6Ly90Lm1lL2ZhbWVsZXNzbmVzcw==` | `https://t.me/famelessness` |
| 10:43:05–19 (20.12) | `0Jgg0L3QtSDRg9GF0L7QtODQuLg==` | И не уходи. |

Остальные короткие окна 21:18–22:31 UTC (новые фразы, `MjA0`→`204`, `QWxwaGEg`→`Alpha `, токены X1/F, строки после 22:29) — в [видео 11](11-lgnzo6-wcfq-walterino-recap.md) и [`../13-evidence-and-recordings.md`](../13-evidence-and-recordings.md) §2.

## PEM-кадры и ключи-обманки

Публичные modulus (hex, 1024 бит) и Base64-префиксы тел ключей (полные PEM-тела в репозиторий не переносятся):

| Ключ | Base64-префикс тела | Публичный modulus (hex) |
|---|---|---|
| `VU5-433` | `AoGBALbC/2Z+MN8d8lP6…` (начало PEM `MIICdg…AoGBALbC`) | `b6c2ff667e30df1df253fae6299c19daa856c919206a954f79637f71f94fe49fac6e1f106347cc5450fdecf71333db053ad243752ba083be892ca0c06b74a231880ef83030705ed4546ec4ba5b4838ef8c08b4041510494328e21b8cb7188ec4a996f07a85b1e262e49e89f1d0a92db4a61a73a7d1729f5bef674a9c21ea8d99` |
| `LG6-208` | `AoGBAK17jvu0l3H0owPZ…` | `ad7b8efbb49771f4a303d97f402ba27413662913da34aadf70d5384acb34889d8ba8057fc74078f1221f0f781cf1c039017cbdb783caa1f5d909464d2a583431d61ec222066e15333e065d29213070a7f61f8a94df8e384f49f7890a2938408ffe7e5384b2ed3a97f7e365c0fade43b9eadf9c2c7173f359de9f468528ca74bf` |
| `6HI-364` | `AoGBAMejk42ooHFrJdWq…` | `c7a3938da8a0716b25d5aa066472141a4f7b8b0039e22e4d85b33a6a5058487de95c11def99b8ed94191ff1237f7043357e0d9bc139b7205e7ddcbe0d32daf34ae0f12a4e508ecf6ce427554d3fc4390f93586fbb5e0a799fc2b919a0ed42e75988398c6c0468cb252ad555c17cabdbb24d46c65c91408a752334968f52b5643` |
| `#002397` | `AoGBAJvKbhHC9dqeX9Vj…` | `9bca6e11c2f5da9e5fd563f6fbb1b8c3d257e49d797271f5617f4ab087f04131832e51fe1daa539842f15127435e374e46f9324ea042a79983e6ef43bb99dc68c2f9207f9b710ea00917511a2ca59cb4b3f1e3c394ecad1e42c3e43a0ca02eaf062ccf13c78cc52e004fdfa36610afacfbb0c03eb26680a1d8bdd9b79881ba2b` |

- `VU5-433` (18:34:29), `LG6-208` (18:29:35), `6HI-364` (18:53:21) — валидные RSA-1024 PKCS#8, но модули не равны `nA`, `gcd=1`, OAEP не проходит.
- `#002397` (19:40:48, sq 8404) — четвёртый отдельный валидный ключ: SHA-256 PEM `0e44e90244f8ea8612f2e0002495d3c248a36978f8b6ce79aceef8384ff3d311`, `openssl pkey -check` → `Key is valid`; не цель.
- Три фальшивых PEM 09:26 (20.12) — случайный Base64 без PKCS#8-префикса и маркера.

![PEM VU5-433](../images/13-theories-evidence/04-pem-key-vu5-1834.png)

*PEM `VU5-433` — валидный RSA-1024, не `nA`.*

![PEM LG6-208](../images/13-theories-evidence/05-pem-key-lg6-1829.png)

*PEM `LG6-208` — валидный RSA-1024, не `nA`.*

![PEM 6HI-364](../images/13-theories-evidence/06-pem-key-6hi-1853.png)

*PEM `6HI-364` — валидный RSA-1024, не `nA`.*

![PEM #002397 и окна DVR](../images/15-dvr-and-site-update/04-pem-002397-and-dvr-windows.png)

*PEM `#002397` (префикс и публичный modulus), проверки `openssl`/`gcd`/OAEP, RDP-кандидат `AAB-324/PCHKHNYM` и другие окна DVR.*

## Радио-HUD, Base64-тикер и кадры

![Радио-экран и Base64-фрейм](../images/13-theories-evidence/07-radio-base64-frame-2221.png)

*Радио-экран/Base64-фрейм в окне 22:21 UTC.*

![Синий терминал 22:31–22:32 UTC](../images/15-dvr-and-site-update/02-blue-terminal-2231.png)

*Синий терминал 22:31–22:32 UTC и тайминг строк `? / Нет / Да / Нет / Нет / Да`; `timecode 7:32` попадает внутрь экрана.*

## Связь с сайтом, Minecraft и официальными каналами

- Стрим `RXC3l0hbegs` шёл параллельно с ручной цепочкой состояний `komputerhelp24.ru`; `find.webm` и `timecode 7:23 → 7:32` относятся к этой ветке (подробно — в [видео 13](13-sites-doronin-and-communities.md)). На `find.webm` EBML-разбор: 110 339 байт, VP9 1×1 px, 1000 байт-в-байт идентичных 28-байтовых кадров с шагом 60 000 000 с (суммарно 1 млрд минут), аудио/тегов/вложений/хвоста нет — носителем ключа он не является. `timecode 7:23` и `7:32` — таймкоды DVR-ленты (22:23:40 и 22:32:40 UTC), а не файла.
- **«Ключ потока» = `RXC3l0hbegs`:** ID стрима вводят на табличке в спавн-хабе Minecraft (`147.45.199.32:25565`, Alpha 1.2.6), и открывается общий/заселённый мир (постройки игроков, табличка `Kvartita / of / Player524_999`, 5 сундуков, 10 печей, 213 факелов, 187 блоков портала, 885 обсидиана, спавнер). Другие строки (`VU5-433`, `LG6-208`, `6HI-364`, `keyF-0288`, `station 20-04`, `20-04`, `Поток`, `stream`, `7:23`, `7:32`, `204`) дают пустые сгенерированные миры; ключей/`nA`/PEM/паролей/URL в мире нет. `201.58.191.193:25565` — TCP открыт, но Minecraft-ответа нет. Подробнее — в [видео 13](13-sites-doronin-and-communities.md).
- Официальные каналы `t.me/krip204` и `vk.ru/kriper2004` появились позже, 20.12; их связь с `RXC3l0hbegs`/`nA` и фрагмент ключа `100 из 800 байт` разобраны в [видео 13](13-sites-doronin-and-communities.md).

![Base64-тикер и ключ потока](../images/14-latest-findings/01-base64-ticker-and-stream-key.png)

*Расшифровка нижнего Base64-тикера и «ключа потока» = `RXC3l0hbegs`.*

![Minecraft: ключ потока и миры](../images/14-latest-findings/02-minecraft-stream-key-worlds.png)

*Проверка таблички в Minecraft: `RXC3l0hbegs` открывает общий мир; остальные строки — пустые миры.*

![Состояния компьютераhelp24.ru](../images/13-theories-evidence/01-komputerhelp24-states-timeline.png)

*Хронология состояний `komputerhelp24.ru` от `204` до треугольника/`fin`/невидимой кнопки.*

![find.webm: карточка проверки](../images/13-theories-evidence/03-find-webm-card.png)

*`find.webm`: 110 339 байт, 1000 одинаковых 1×1 VP9-кадров; не носитель ключа.*

## Полный длинный Base64-тикер 22:09:58–22:20:16 UTC и его декод

- Источник: `hjYfLfSo82M` (окно 19.12 21:37:15–23:14:17 UTC) и те же кадры в `RXC3l0hbegs`; 619 кадров 1 fps, канвас 3816 глифов, паддинг `==` в конце. В видео Walterino `Lgnzo6_wCFQ` — тот же тикер (перезапись, не лучшее качество).
- Длина строки: **3816** (валидный Base64, `len%4=0`); SHA-256 строки: `4dd9b012aaf5354b9a9d4bc1030feb2054bb143ea9bf848bf33e18bebea86896`.
- Декод: ровно **2860 байт**; SHA-256 бинарника: `505a7c355db855ae4c477ed2473c4d6dfe55edd4315f65cae8e4d7c6d4fe049d`; энтропия 7.93102 бит/байт, χ²=267.7 (z=0.56), IC=0.00392, все 256 значений байт, 4+ байтных повторов нет; нет UTF-8/магии/сжатия/PEM/URL/`nA`/`a202adab`/`KICrat`/`AoGBA`. Все проверенные сдвиги/ROT/XOR/AES/RC4/ChaCha/сжатия — отрицательно; это равномерный случайный/декоративный блоб, не ключ и не ссылка.
- Начало hex-декода: `d5a4691d8365b3d6d95b8f01973153361c01b6b631219262ef740b06226e2bdf1c7ad3b77debefdf09be4e901c04979fc10e664b61cfcf80f23c991620c07a46`.
- Конец hex-декода: `a94441d1a135de4b491350332fb177a7bc329be665a1add50fa54423cded17b5c234dffeb69cf4d23581bb31c61df314216022e6421b307d41737d52a0bca886`.

### Полная строка Base64 (3816 символов)

```text
1aRpHYNls9bZW48BlzFTNhwBtrYxIZJi73QLBiJuK98cetO3fevv3wm+TpAcBJefwQ5mS2HPz4DyPJkWIMB6Rg5FbaFJ0Zu1+etbLZXNn5EVRamwqA8Dj5W2/trkXQ2tdOKFjiCvMoQY2VcP08yCJYORU9ghD0dgahReT85HgcxE4sIDv7zGpKuV6wCymjesSwDxfGWvp6Ek6hUo3KuGOj+vWNsANyWsuOeFwfq2FCRUptp7e9o/92/zC5bYV1xX2k+dHl7ZqAj8mCBhRwtsxBaO7agjn/BJlWL0+Tpwpscq7yiEKNXIOhtjTU8iC8S47f0j8aFddmJILQQnI8h/nbHvdBlCLIYfqM6jnW1oPvmCvmrYGU5eeGXIb1wntkgVHrdRmQFvMZP9BcevMDFW8zpcds31Iy/TlxTI7LZ38XyKKt28TCvhsBSZPc2YKSWKQ9f+DMnRBYRt9BCdz8eO9DhUnYvzSWR6GfniAnI42mz75i9Tr0f4Xao194Ho+97v//WaHN6ysTIy/U4bKAUxza02sMltn570dGX3vkTPUouK2ODQaVMkqzf1exTawTSlkrhq9FEg02QPe9lxAMjFsd4pI4mRxBIFjC4H1c5oh6kldtYPM1FoRxYOSMmBDTUiZgjs+SrPT6EIKBij1Vw3RAbCC3fj6aSB1GIbFMU82Pm/YXJz7C2P5fkmNUp4NZucSBOxXWauiZ0s/mC5D5y2fl7BA3qPanmRA2z/swGsinuV98ZfB8VcPRis+UIjol+7hDjHJhxmepCHnXWclDKPu4yDpUVBg4jMzLApr25lg62ScSamoc1Qg8Oyedq9je990JSEbo4MeLnEiALbY+rSH6PbmhNRoxfaxdxQRgSb8qOfPp7OQ1x3LPT3fXt8/y0MR8ekpZ5i1FGYSMsSOSA4sf18ADVWyVQ5CiSzfuZ6vKzNXmWQyEOuofyIa4Upo6ttMJU86Ti2QM2IJVgOYf/jd0odSqJBDLISDP1i/TOSTT8+g9RdzchVcosJ9ApJyHo2ZsyH/AQARsm99mo7I7AQ1+57+yhlV+lP1eU+Wwas9PxS4P1xIQULJ7StjYKtW0IDdQtB8wilT5Qz5LM04P7BlYrlKHOre3GjIGh9RmC7gCZU1FF93msHOIqKR3pFTm3+bkU0ptrvA7GqG62m//Wy06ykARJ4lNN08g9jlqT9LLJAnQcM79EXhxSIKQ71PwhGaIXKHUAPgTkhri2g/1F5EnY0AyoeZQVtDF+3xLCsS4SaWcdqSEBVJ4FrbGUlO7VF5IAIo41vWPWMhVxdeXf6ljIhmM3qqD6wH0qv3tVqDmKaTyQjEDztlttbaxfNSUNFj55Ni6XFw5JeiBnpkrVYq2iFKT06rILEJ1oRtko26uBnRJkB7+Fn24GG57pTAyBcohteGwWyygUl+TIzrtS6HS70fHwgYSQ3kQd6X0fjV2gCyXLSUubiCbVBHXuzkgWyfVM//5UsRB1F+QGBFZDGv1TK5T79/C8VRuTVocD+stcMV0al/NBAQJV3hrwSxPrliyIrDjuuJK1JS7uuyZDguZMSsjz0l3/jfU3mUg2cKc7MIoLY5NVjfGhRCy0HXqmXI7q8dnR+26Cuj9LHsviKbyJQg7i9XGa0wqBhixlXNBuITJv8Vby0euW7p0K2EUx18GScgKydYbOzrMzv2PESBeZFu8vYSKvg91tVQ+N++JbGA98WLDRJwLCIrjiIpaeoT5sbsB1uuihutK0Oi6bviie+32iKRYkvzvrzoX5Z6XcO3NsdD9z9z9Vy+kwTUpKvmjp1zM+1StfDaCrbPdLhQmnqSUdO0vP2AmbaG8z/5RbsxYj8+EDlp4Y/QuAU/uq2+TVfSuCPLFZ9FNGszme4ERbYtxsE7nHInDz9K5TupO8jlXUqyQTunZE3b8M4BfJb6dOw4+/PE5wHAdZnEw9+smOqegKTqCFXuPTnJMx74SpSUbDV3PpW2+rXrSBEcbo5daE9S6ZDWWjohrc3geIFFmbbRCGrF8pcTMUF+yTTYI6N1jf5FTyaseKh64JDaTa+bf8wVBvpnHijMcSN7TB9kOTbCQfhcnMdNZfz7jbn+eSdV6kqwP/+IKyA4oRl/Ja4GYs9j3ucI6I2yCnMziy8fZUwwM6ZFStyby6RsIdpO9xT+fePsdYsIpxRt0M+HVDqh1mHsWyJaMk7ANvxYLMnKAb9H0GHJwLObGWqFuD9m40J7LiBGtSuk9CS/pL/8dmLcHXmkJrrvOH0Oj8c6fghFJf0g6iG5yQ8b1VVBeOTxjOYWr8OEGUWANV5hm7mPHvBOTD+O919DKkdbG1zOZ2Z1BbNRDyWi0R1YHMkIkW7tfSTB1zP/IDmfO6f55osMECtw2PHw4742BxCJLqLOQC4+7zG9RkfaC2fFWA9NhNgVDLfOhYGZ+QozzFejfGGUILh3du+cthT6AQVmIWgydm/800PvbSkZ/5GMxh0KiV+iAbax97FP5LwPUA6rMJiCPHeRsp1J/wugnEfiLrVhA9986mvLfOEUxfGTMQZUQi4T6cKB8tgYTEpEUxUv8LvyBgvr6dGZvfIEMoGgiRgzgN/lGJrFMe8HjrPWHLVBXr4ubno+ZtD7iQzGxhHX2SLZdedulbs1uvFK7tYHVs7c3ABF88nkX1aRI9BPPkPD88UIHV6lGXV3ROElrAPrvItjWaHFmSOu14rFBx93OjgMFgOTjVq4WMP5sl0hInOIiEOvw9e2MSDb2tUhqKAGXybd3QCFtOGlPs7sbzfjlMFScHAgCDZ2XwZJyoRf88PxCNdg340NRhJuINkJo+cTkKQc/7s7VuFtgrI+QPqlMEYD6j4OK3Qj3gzujyVT7kUCy5Xmk1hKDB46VTyRDNlg1Ue06oU8TKi4bp0FxIbaSc9WuzS3Qe0rzME4LhTQsi+82+JS4pznU1MuGx0wAMTyiZ04Yjg8uKlHsgBaCM+VXzUnhLeuVj1WMUSZnnvJ6WRflU1VNxmHLU0JUC2mU7AvjPavFG35ELH20ky1jNat5TACv6XQ7FX+iVWbxa6vX/Io8zc8cldHRvpSXoJRT0rEsCfOxYWgfiSVBIViW5y0ZKPNnh+tmuGFspv83JJSyfLoJAuDtkSAn2I5ms28ubNVzINU/cNpqwYlU3ZNYCdvzs4cVwzMyy4Lh/lafV4Eji696Fw6D1XVdGQY79+imhD2HuoKY3Kx3bI4PqhsySsrhsibVl7VNBkeIHxOjtLjr4TrRMO/2hgRdZFTX4PrvhPcSgQQHjUiFpsOqOoCzMA62bqxcWW4nFhJBqEL+PnfXFJ+RAumwNQC81UMiSaBgcE8SPCEhqmAYGSSysIO9REB8WZ3S3uUboXyuv3Qk2ARlb2TRlMxECjhGa9ZylTeLAT0gNeHE2S1CUmcg8DJzrre4Glxfw6zDutvDpKxqj4Ts4Q+SyKqkqGS5jjxaesp2bFDXArqxybYAKEs1GNCRIOdFgsybsGKjLoTI8q19WLk7bQXJWDZx8X+7iZIkPiPh3NsVFMsdg2c82Co0+YPcXTeEeIWzqYB0HcDIF6KVp07KQlA5N7UhCwk6trpyv5T0EKkZMnfKG+PtqSkT8nvvhVjU3Ar0rhiPlOu9tFlxjA0N4YXMMRWMss2p/sDSJrvCKKmjonHWqNKxUoaQOgjvWxr/W0ZQ/RwQPIDsGtsb3OSNSTemAgmRhoWsaMZOdoP77KHnDBjyJI4esFnCRgvxTgtCOrqURB0aE13ktJE1AzL7F3p7wym+Zloa3VD6VEI83tF7XCNN/+tpz00jWBuzHGHfMUIWAi5kIbMH1Bc31SoLyohg==
```

### Полный hex-декод (2860 байт = 5720 hex-символов)

```text
d5a4691d8365b3d6d95b8f01973153361c01b6b631219262ef740b06226e2bdf1c7ad3b77debefdf09be4e901c04979fc10e664b61cfcf80f23c991620c07a460e456da149d19bb5f9eb5b2d95cd9f911545a9b0a80f038f95b6fedae45d0dad74e2858e20af328418d9570fd3cc8225839153d8210f47606a145e4fce4781cc44e2c203bfbcc6a4ab95eb00b29a37ac4b00f17c65afa7a124ea1528dcab863a3faf58db003725acb8e785c1fab6142454a6da7b7bda3ff76ff30b96d8575c57da4f9d1e5ed9a808fc982061470b6cc4168eeda8239ff0499562f4f93a70a6c72aef288428d5c83a1b634d4f220bc4b8edfd23f1a15d7662482d042723c87f9db1ef7419422c861fa8cea39d6d683ef982be6ad8194e5e7865c86f5c27b648151eb75199016f3193fd05c7af303156f33a5c76cdf5232fd39714c8ecb677f17c8a2addbc4c2be1b014993dcd9829258a43d7fe0cc9d105846df4109dcfc78ef438549d8bf349647a19f9e2027238da6cfbe62f53af47f85daa35f781e8fbdeeffff59a1cdeb2b13232fd4e1b280531cdad36b0c96d9f9ef47465f7be44cf528b8ad8e0d0695324ab37f57b14dac134a592b86af45120d3640f7bd97100c8c5b1de29238991c412058c2e07d5ce6887a92576d60f33516847160e48c9810d35226608ecf92acf4fa1082818a3d55c374406c20b77e3e9a481d4621b14c53cd8f9bf617273ec2d8fe5f926354a78359b9c4813b15d66ae899d2cfe60b90f9cb67e5ec1037a8f6a7991036cffb301ac8a7b95f7c65f07c55c3d18acf94223a25fbb8438c7261c667a90879d759c94328fbb8c83a545418388ccccb029af6e6583ad927126a6a1cd5083c3b279dabd8def7dd094846e8e0c78b9c48802db63ead21fa3db9a1351a317dac5dc5046049bf2a39f3e9ece435c772cf4f77d7b7cff2d0c47c7a4a59e62d4519848cb12392038b1fd7c003556c954390a24b37ee67abcaccd5e6590c843aea1fc886b8529a3ab6d30953ce938b640cd8825580e61ffe3774a1d4aa2410cb2120cfd62fd33924d3f3e83d45dcdc855728b09f40a49c87a3666cc87fc040046c9bdf66a3b23b010d7ee7bfb286557e94fd5e53e5b06acf4fc52e0fd7121050b27b4ad8d82ad5b4203750b41f308a54f9433e4b334e0fec1958ae52873ab7b71a320687d4660bb802654d4517dde6b07388a8a477a454e6dfe6e4534a6daef03b1aa1bada6fff5b2d3aca401127894d374f20f6396a4fd2cb2409d070cefd117871488290ef53f08466885ca1d400f813921ae2da0ff5179127634032a1e65056d0c5fb7c4b0ac4b849a59c76a48405527816b6c65253bb545e48008a38d6f58f58c855c5d7977fa96322198cdeaa83eb01f4aafded56a0e629a4f2423103ced96db5b6b17cd4943458f9e4d8ba5c5c3925e8819e992b558ab6885293d3aac82c4275a11b64a36eae067449901efe167db8186e7ba5303205ca21b5e1b05b2ca0525f93233aed4ba1d2ef47c7c2061243791077a5f47e3576802c972d252e6e209b5411d7bb39205b27d533fff952c441d45f901811590c6bf54cae53efdfc2f1546e4d5a1c0feb2d70c5746a5fcd04040957786bc12c4fae58b222b0e3bae24ad494bbbaec990e0b99312b23cf4977fe37d4de6520d9c29cecc2282d8e4d5637c68510b2d075ea99723babc76747edba0ae8fd2c7b2f88a6f225083b8bd5c66b4c2a0618b1957341b884c9bfc55bcb47ae5bba742b6114c75f0649c80ac9d61b3b3acccefd8f11205e645bbcbd848abe0f75b5543e37ef896c603df162c3449c0b088ae3888a5a7a84f9b1bb01d6eba286eb4ad0e8ba6ef8a27bedf688a45892fcefaf3a17e59e9770edcdb1d0fdcfdcfd572fa4c135292af9a3a75cccfb54ad7c3682adb3dd2e14269ea49474ed2f3f60266da1bccffe516ecc588fcf840e5a7863f42e014feeab6f9355f4ae08f2c567d14d1acce67b81116d8b71b04ee71c89c3cfd2b94eea4ef2395752ac904ee9d91376fc33805f25be9d3b0e3efcf139c0701d667130f7eb263aa7a0293a82157b8f4e724cc7be12a5251b0d5dcfa56dbead7ad204471ba3975a13d4ba6435968e886b73781e2051666db4421ab17ca5c4cc505fb24d3608e8dd637f9153c9ab1e2a1eb82436936be6dff30541be99c78a331c48ded307d90e4db0907e172731d3597f3ee36e7f9e49d57a92ac0fffe20ac80e28465fc96b8198b3d8f7b9c23a236c829ccce2cbc7d9530c0ce99152b726f2e91b087693bdc53f9f78fb1d62c229c51b7433e1d50ea875987b16c8968c93b00dbf160b3272806fd1f41872702ce6c65aa16e0fd9b8d09ecb8811ad4ae93d092fe92fff1d98b7075e6909aebbce1f43a3f1ce9f8211497f483a886e7243c6f555505e393c633985abf0e10651600d579866ee63c7bc13930fe3bdd7d0ca91d6c6d73399d99d416cd443c968b44756073242245bbb5f493075ccffc80e67cee9fe79a2c3040adc363c7c38ef8d81c4224ba8b3900b8fbbcc6f5191f682d9f15603d3613605432df3a160667e428cf315e8df1865082e1dddbbe72d853e804159885a0c9d9bff34d0fbdb4a467fe463318742a257e8806dac7dec53f92f03d403aacc26208f1de46ca7527fc2e82711f88bad5840f7df3a9af2df3845317c64cc4195108b84fa70a07cb60613129114c54bfc2efc8182fafa74666f7c810ca06822460ce037f94626b14c7bc1e3acf5872d5057af8b9b9e8f99b43ee24331b18475f648b65d79dba56ecd6ebc52bbb581d5b3b73700117cf27917d5a448f413cf90f0fcf1420757a9465d5dd138496b00faef22d8d668716648ebb5e2b141c7ddce8e030580e4e356ae1630fe6c9748489ce22210ebf0f5ed8c4836f6b5486a280197c9b77740216d38694fb3bb1bcdf8e530549c1c08020d9d97c19272a117fcf0fc4235d837e34351849b88364268f9c4e429073feeced5b85b60ac8f903ea94c1180fa8f838add08f7833ba3c954fb9140b2e579a4d61283078e954f244336583551ed3aa14f132a2e1ba7417121b69273d5aecd2dd07b4af3304e0b85342c8bef36f894b8a739d4d4cb86c74c00313ca2674e188e0f2e2a51ec80168233e557cd49e12deb958f558c5126679ef27a5917e553554dc661cb5342540b6994ec0be33dabc51b7e442c7db4932d6335ab794c00afe9743b157fa25566f16babd7fc8a3ccdcf1c95d1d1be9497a09453d2b12c09f3b161681f892541215896e72d1928f36787eb66b8616ca6ff372494b27cba0902e0ed912027d88e66b36f2e6cd57320d53f70da6ac18954dd935809dbf3b38715c33332cb82e1fe569f5781238baf7a170e83d5755d19063bf7e8a6843d87ba8298dcac776c8e0faa1b324acae1b226d597b54d0647881f13a3b4b8ebe13ad130eff686045d6454d7e0faef84f7128104078d4885a6c3aa3a80b3300eb66eac5c596e27161241a842fe3e77d7149f9102e9b03500bcd5432249a060704f123c2121aa60181924b2b083bd44407c599dd2dee51ba17caebf7424d804656f64d194cc440a38466bd67295378b013d2035e1c4d92d42526720f03273aeb7b81a5c5fc3acc3badbc3a4ac6a8f84ece10f92c8aaa4a864b98e3c5a7aca766c50d702bab1c9b600284b3518d09120e74582cc9bb062a32e84c8f2ad7d58b93b6d05c9583671f17fbb8992243e23e1dcdb1514cb1d83673cd82a34f983dc5d37847885b3a980741dc0c817a295a74eca42503937b5210b093ab6ba72bf94f410a9193277ca1be3eda92913f27bef8558d4dc0af4ae188f94ebbdb459718c0d0de185cc31158cb2cda9fec0d226bbc228a9a3a271d6a8d2b15286903a08ef5b1aff5b4650fd1c103c80ec1adb1bdce48d4937a60209918685ac68c64e7683fbeca1e70c18f2248e1eb059c2460bf14e0b423aba94441d1a135de4b491350332fb177a7bc329be665a1add50fa54423cded17b5c234dffeb69cf4d23581bb31c61df314216022e6421b307d41737d52a0bca886
```

## Статус и что осталось

- **Ключей/`nA`/маркера нет** ни в проверенных 720p-кадрах, ни в PEM-экранах, ни в Base64-тикерах, ни в Minecraft-мирах. Длинный тикер и токены — случайные блобы; фразы — сюжетные/абсурдные.
- **Остаток:** OCR 856 dial-экранов (сделано 8/856); полный покадровый скан 720p/160p ленты после окончания/появления VOD; проверка поздних окон 20.12. Часть коротких (<2 с) вставок между проверенными sq теоретически возможна.
- Подробные приложения: [`../07-progress-ledger.md`](../07-progress-ledger.md) — журнал покрытия; [`../09-latest-leads-and-theories.md`](../09-latest-leads-and-theories.md) — дельта-лиды, DVR, тикер, терминал; [`../13-evidence-and-recordings.md`](../13-evidence-and-recordings.md) — кадры, клипы и таблица записей; [`../03-media-audio-side-branches.md`](../03-media-audio-side-branches.md) — медиа/аудио; [`../README.md`](../README.md) и [`../00-video-dossiers.md`](../00-video-dossiers.md) — индекс.

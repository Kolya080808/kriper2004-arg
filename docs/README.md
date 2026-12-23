# Документация ARG kriper2004 — карта по видео (порядок прохождения)

Это публичная документация моего расследования ARG kriper2004. Главный вход — **отдельные файлы по видео и стримам в корне `docs/`**, в порядке прохождения цепочки: видео 1 → 2 → 3 → 4 → 5 → 6 → 7, затем live-стримы 8 → 9 → 10 и боковые ветки 11 → 12 → 13. Старые тематические документы `01`–`10` и `13` перенесены без переименований в [`appendix/`](appendix/) как подробные отчёты/архив.

Срез: **23.12.2026 ~16:30 UTC**. Целевой приватный ключ/открытый текст финального RSA-1024 пока не найдены; перебор `window_scan` идёт (`found=null`). Новое официальное видео Крипера «Информация» на YouTube `@kriper2004` (`vdO39kSQrsQ`, 23.12 15:16:44 UTC): в доступных метаданных/описании и проверенных комментариях крипто-артефактов/ключей нет; транскрипт/аудио публично недоступны из-за YouTube bot-check; «вы молодцы» — только со слов зрителей/пользователя, не подтверждено (транскрипция не подтверждена). В `t.me/krip204` всё ещё 3 поста, второй части ключа нет.

## Видео и стримы — в порядке прохождения ARG

1. [Видео 1. «0 0» (`LXYMa45krME`) → `nZTLI2PK0fE`](1-0-0.md) — три слоя звука (Морзе 1000 Гц, голос, цифры на спектрограмме), 11 загадок, часы/двоичный дом/Полибий, викторина; код в `scripts/solutions/1-0-0/`.
2. [Видео 2. «майнкрафт летс плей серия 3» (`nZTLI2PK0fE`) → `fE8t0TVPiq0`](2-minecraft-series-3.md) — негативная вставка на кадрах 17437–17439 (9:41.815–9:41.915), флаги/регистр, `∞`→`8`; код в `scripts/solutions/2-minecraft-series-3/`.
3. [Видео 3. «майнкрафт летс плей серия 666» (`fE8t0TVPiq0`) → `aZF9-KtOEZM`](3-minecraft-series-666.md) — двухтональная азбука Морзе 127/197 Гц, 35 импульсов, регистр по тону; код в `scripts/solutions/3-minecraft-series-666/`.
4. [Видео 4. Часовой «0» (`aZF9-KtOEZM`) → `EB-1yVMK5l8`](4-chasovoy-0.md) — «час тишины»: максимум яркости за 108 000 кадров H.264 (порог 80), лицо и адрес; звук — абсолютный ноль; код в `scripts/solutions/4-chasovoy-0/`.
5. [Видео 5. «ointofnoretur» (`EB-1yVMK5l8`) → `EpVLMRupVRE`](5-pointofnoretur.md) — строка `EpqVLMZRup2VRE`, удаление каждого 4-го знака справа (`q`, `Z`, `2`); 364 варианта перебора; код в `scripts/solutions/5-pointofnoretur/`.
6. [Видео 6. «поздравляем» (`EpVLMRupVRE`) → `mPEs-TdmdQk`](6-pozdravlyaem.md) — последний кадр №899 (29.9966 с), 11 предметов и смайлики `PETQ`; код в `scripts/solutions/6-pozdravlyaem/`.
7. [Видео 7. «конец» (`mPEs-TdmdQk`): финальный RSA-1024](7-konec.md) — `nA`, OAEP-SHA-256, ловушка `nD`, маркер `AoGBAKICratUsY89t+4A`, все атаки/seed/окно/перебор, двухфронтовый CPU+CUDA (хост и ноутбук), статус; код в `scripts/solutions/7-konec/`.
8. [Видео 8. Старый live-стрим `KcUNjUUsIWc` — «Топ 10000 самых приватных ключей»](8-live-stream-top-10000-private-keys.md) — ранги `#3301/#2004/#204`, финал `#14–#1`, ключ №1 `9cb3ff77…`, homoglyph `к`, «КОНЕЦ»/рабочий стол/Блокнот, RDP-пары, ключи-обманки, archive.org; код в `scripts/solutions/8-live-stream-top-10000-private-keys/`.
9. [Видео 9. Новый live-стрим `RXC3l0hbegs` — «station 20-04»](9-live-stream-station-20-04-rxc3l0hbegs.md) — таймлайн, «СЕКТОР», **полные PEM-блоки и проверки четырёх ключей-обманок `LG6-208`/`VU5-433`/`6HI-364`/`#002397`**, длинный Base64-тикер 3816→2860 байт, радио-HUD `4625`, синий терминал 22:31 и `timecode 7:32`, «И не уходи.», DVR/POT, Minecraft «ключ потока»; код в `scripts/solutions/9-live-stream-station-20-04-rxc3l0hbegs/`.
10. [Видео 10. Новый live-стрим `3yUki0gNevU` — «Штаб-квартира 20-04. Прямая трансляция.»](10-live-stream-shtab-kvartira-20-04-3yuki0gnevu.md) — DVR, морзе 883 Гц и русские слова, CCTV-экраны/цифры, storyboard M61 BIOS (в 720p не подтверждён), 52:14, сдвиг ~1432 с, **официальные Telegram/VK/YouTube Крипера (`t.me/krip204`, `vk.ru/kriper2004`, `@kriper2004` — «Информация» `vdO39kSQrsQ`, канал сообщества `kripershifer1` #63–#67), дата `31/12/26`, «первый ключ из десяти» — 100 из 800 байт PKCS#8 PBES2/PBKDF2**; код в `scripts/solutions/10-live-stream-shtab-kvartira-20-04-3yuki0gnevu/`.
11. [Видео 11. Сторонний fan-recap Walterino `Lgnzo6_wCFQ`](11-lgnzo6-wcfq-walterino-recap.md) — явно сторонний/не официальный; новые короткие Base64-фразы старого стрима, токены X1/F, длинный тикер совпадает с `hjYfLfSo82M`, тизер 21.12; код в `scripts/solutions/11-lgnzo6-wcfq-walterino-recap/`.
12. [Видео 12. Боковые видео и ветки](12-side-videos.md) — Krutoi `OtMGZtZX22w` (Виженер → `EXSPECTATE…`), Esperanto, `tOzczJ_aCw0`, перезаливы/`khuZ5192zgI`/`khZn`/`V2pDfgASIMM`, ролики Viktor, `DIVINASTI`, fan-recap/записи, короткие/недоступные эфиры; код в `scripts/solutions/12-side-videos/`.
13. [Видео 13. Сайты Доронина, сообщества и инфраструктура](13-sites-doronin-and-communities.md) — `komputerhelp24.ru` (вся цепочка состояний, `find.webm`, `url.png`, `hint.wav`→`20-04`, `REMEMBER.png`, `12PSJ+3`, `new stage`→`door04`→`he escaped`, `21:12`/`tommorow 21:12`/`scale.png`), `cicada204.ru`, `computerhelp24.ru`, `kriper.cyou`, `band-dove-i3ovb.ship.place`, archive.org, Minecraft, Discord, RDP `AAB-324/PCHKHNYM`; **официальные TG/VK Крипера — см. видео 10**; код в `scripts/solutions/13-sites-doronin-and-communities/`.

## Подробные отчёты и архив — `appendix/`

> **Примечание:** файлы `appendix/*` — исторические срезы на 20–22.12.2026 (хронология сохранена как есть); актуальный статус, даты и цифры — в корневом [`README.md`](../README.md) и корневых файлах `docs/1..13`.

| Файл | За что отвечает |
|---|---|
| [`appendix/00-video-dossiers.md`](appendix/00-video-dossiers.md) | Краткий индекс по видео/стримам и веткам со ссылками на видео-файлы и приложения. |
| [`appendix/01-final-rsa.md`](appendix/01-final-rsa.md) | Финальный RSA-1024 из ролика «конец» (`mPEs-TdmdQk`): параметры, `nA`, шифротекст, `nD`, проверенные атаки, целевой маркер/структура PEM-DER. |
| [`appendix/02-live-stream.md`](appendix/02-live-stream.md) | Старый live-стрим `KcUNjUUsIWc`: идентификация, механика карточек, homoglyph `к`, тайминги, HLS/DVR-пайплайн, финал и добор сегментов. |
| [`appendix/03-media-audio-side-branches.md`](appendix/03-media-audio-side-branches.md) | Медиа/контейнер/аудио финального ролика и видео 4–6, Krutoi `OtMGZtZX22w`, Esperanto-пост, Telegram-WAV, ложные ветки. |
| [`appendix/04-osint-and-community.md`](appendix/04-osint-and-community.md) | OSINT и сообщество: сторонние разборы, каналы, Telegram, live-чат, ветка «Доронин Сергей», RDP, `komputerhelp24.ru`, ранние срезы стримов. |
| [`appendix/05-infrastructure-and-queue.md`](appendix/05-infrastructure-and-queue.md) | Инфраструктура исследования: очередь ресурсов, watchdog/wake-watcher, лимиты CPU, живучесть после очистки временного каталога. |
| [`appendix/06-timeline-and-status.md`](appendix/06-timeline-and-status.md) | Хронология событий (UTC) и общий чек-лист статусов. |
| [`appendix/07-progress-ledger.md`](appendix/07-progress-ledger.md) | Журнал покрытия и отрицательных результатов: что уже проверено, тупики, текущий перебор и обновления 20–21.12. |
| [`appendix/08-unconfirmed-theories-and-leads.md`](appendix/08-unconfirmed-theories-and-leads.md) | Большой каталог неподтверждённых теорий, слухов и открытых лидов по стримам, сайтам, OSINT и математике. |
| [`appendix/09-latest-leads-and-theories.md`](appendix/09-latest-leads-and-theories.md) | Свежие лиды и изменения после 00:20 UTC 20.12: сайт, стримы, DVR-прорыв, тикер, синий терминал, PEM `#002397`, официальные анонсы. |
| [`appendix/10-theories-factcheck.md`](appendix/10-theories-factcheck.md) | Матрица статусов и фактчек: `подтверждено`/`опровергнуто`/`не подтверждено`/`фольклор-троллинг` с доказательствами и ссылками. |
| [`appendix/13-evidence-and-recordings.md`](appendix/13-evidence-and-recordings.md) | Свежие доказательства, кадры и записи 20.12: `3yUki0gNevU`, fan-recap `Lgnzo6_wCFQ`, официальные анонсы Telegram/VK и таблица всех известных записей/фрагментов. |

## Быстрая навигация по задачам

- **Понять всю цепочку за 5 минут** → [`../README.md`](../README.md) (разделы 1–7), затем видео-файлы [`1-0-0.md`](1-0-0.md) → [`7-konec.md`](7-konec.md) и [`appendix/00-video-dossiers.md`](appendix/00-video-dossiers.md).
- **Финальный RSA и почему он не ломается** → [`7-konec.md`](7-konec.md), [`appendix/01-final-rsa.md`](appendix/01-final-rsa.md), [`appendix/07-progress-ledger.md`](appendix/07-progress-ledger.md), [`appendix/10-theories-factcheck.md`](appendix/10-theories-factcheck.md) раздел 1.
- **Старый стрим «Топ 10000 ключей»** → [`8-live-stream-top-10000-private-keys.md`](8-live-stream-top-10000-private-keys.md), [`appendix/02-live-stream.md`](appendix/02-live-stream.md), [`appendix/07-progress-ledger.md`](appendix/07-progress-ledger.md) раздел 3.
- **Ночной стрим «station 20-04» и четыре ключа-обманки** → [`9-live-stream-station-20-04-rxc3l0hbegs.md`](9-live-stream-station-20-04-rxc3l0hbegs.md), [`appendix/09-latest-leads-and-theories.md`](appendix/09-latest-leads-and-theories.md), [`appendix/13-evidence-and-recordings.md`](appendix/13-evidence-and-recordings.md).
- **Стрим «Штаб-квартира 20-04» (`3yUki0gNevU`) и официальные Telegram/VK** → [`10-live-stream-shtab-kvartira-20-04-3yuki0gnevu.md`](10-live-stream-shtab-kvartira-20-04-3yuki0gnevu.md), [`appendix/09-latest-leads-and-theories.md`](appendix/09-latest-leads-and-theories.md), [`appendix/13-evidence-and-recordings.md`](appendix/13-evidence-and-recordings.md).
- **Fan-recap Walterino `Lgnzo6_wCFQ`** → [`11-lgnzo6-wcfq-walterino-recap.md`](11-lgnzo6-wcfq-walterino-recap.md), [`appendix/13-evidence-and-recordings.md`](appendix/13-evidence-and-recordings.md) раздел 2.
- **Сайты `komputerhelp24.ru`, `cicada204.ru`, `kriper.cyou`, RDP, Minecraft, Discord** → [`13-sites-doronin-and-communities.md`](13-sites-doronin-and-communities.md), [`appendix/04-osint-and-community.md`](appendix/04-osint-and-community.md), [`appendix/09-latest-leads-and-theories.md`](appendix/09-latest-leads-and-theories.md).
- **Что уже опровергнуто и не стоит повторять** → [`appendix/10-theories-factcheck.md`](appendix/10-theories-factcheck.md), [`appendix/08-unconfirmed-theories-and-leads.md`](appendix/08-unconfirmed-theories-and-leads.md), [`appendix/07-progress-ledger.md`](appendix/07-progress-ledger.md) раздел 5.
- **Боковые ветки (Krutoi, Esperanto, перезаливы, Viktor, DIVINASTI, короткие эфиры)** → [`12-side-videos.md`](12-side-videos.md), [`appendix/03-media-audio-side-branches.md`](appendix/03-media-audio-side-branches.md).
- **Код/скрипты решений по видео** → [`../scripts/solutions/README.md`](../scripts/solutions/README.md).
- **Инфраструктура, лимиты, очередь, watchdog** → [`appendix/05-infrastructure-and-queue.md`](appendix/05-infrastructure-and-queue.md), [`../scripts/resource_queue/README.md`](../scripts/resource_queue/README.md), [`../scripts/watch_interesting.sh`](../scripts/watch_interesting.sh).

## Соглашения

- Все времена — **UTC**, если не указано иное.
- Ссылки внутри `docs/` — относительные; изображения лежат в `docs/images/`. В видео-файлах в корне `docs/` пути к изображениям имеют вид `images/...`, к приложениям — `appendix/01-final-rsa.md` и т.п.; в `docs/appendix/` пути к изображениям — `../images/...`, к видео-файлам — `../7-konec.md` и т.п.
- Полные PEM-тела приватных ключей в публичные документы не переносятся, кроме **ARG-ключей, реально показанных на стриме `RXC3l0hbegs`** (`LG6-208`, `VU5-433`, `6HI-364`, `#002397`) — они опубликованы в [`9-live-stream-station-20-04-rxc3l0hbegs.md`](9-live-stream-station-20-04-rxc3l0hbegs.md) как часть сюжета с проверками; целевой ключ неизвестен, остальные ключи приведены префиксами/публичными модулями. **ARG-данные** (пароли/логины/пары RDP из чата и стрима, включая длинный 135-символьный пароль, публичные контакты старого сайта из Wayback, координаты, IP, сообщения/строки, Base32/hex/PBES2-фрагмент, расшифровки) публикуются как часть сюжета; не публикуются личные данные автора репозитория и секреты моей инфраструктуры.
- Сторонние разборы, каналы и публикации сообщества упоминаются как объект OSINT-мониторинга и для сравнения версий; мои выводы основаны на оригинальных видео, кадрах, аудио и DVR-записях.

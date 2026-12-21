# Скрипты решений по видео и веткам ARG

Здесь лежат небольшие переносимые скрипты, которыми я решал/проверял загадки.
Каждая папка соответствует видео-файлу в `docs/`; ничего лишнего (массовый OCR,
увеличение кадров и т.п.) здесь нет — только то, что реально нужно для ответа
или проверки. Все пути задаются аргументами; видео/аудио в репозиторий не
входят, их можно взять по ссылкам из документации.

| Папка | Назначение |
|---|---|
| `1-0-0/` | `solve_morse.py` — Морзе 1000 Гц → `YOUTUBE.COM/WATCH?V=`; `solve_text_layers.py` — Полибий, двоичный дом, часы. |
| `2-minecraft-series-3/` | `solve_flags.py` — извлечь/инвертировать кадр 17437–17439 и собрать ID из флагов. |
| `3-minecraft-series-666/` | `solve_dual_tone_morse.py` — двухтональный Морзе 127/197 Гц → `aZF9-KtOEZM`. |
| `4-chasovoy-0/` | `max_brightness.py` — максимум яркости за 108 000 кадров → `EB-1yVMK5l8`. |
| `5-pointofnoretur/` | `solve_id.py` — удаление каждого 4-го знака справа → `EpVLMRupVRE`. |
| `6-pozdravlyaem/` | `lastframe.py` — последний кадр №899 и таблица объектов → `mPEs-TdmdQk`. |
| `7-konec/` | `rsa_check.py` — `nA`, маркер, `nD`, проверка PEM-обманок, OAEP-SHA-256, Fermat/rho. |
| `8-live-stream-top-10000-private-keys/` | `card_key_check.py` — homoglyph-чистка PEM карточки, проверка модуля/gcd/OAEP. |
| `9-live-stream-station-20-04-rxc3l0hbegs/` | `ticker_stats.py` — статистика Base64-тикера; `verify_stream_keys.py` — проверка 4 PEM-ключей стрима. |
| `10-live-stream-shtab-kvartira-20-04-3yuki0gnevu/` | `decode_morse_883.py` — русский Морзе 883 Гц; `keypart_pbes2.py` — 5 строк Base32 → 100 из 800 байт PKCS#8 PBES2. |
| `11-lgnzo6-wcfq-walterino-recap/` | `decode_phrases.py` — короткие Base64-фразы старого стрима. |
| `12-side-videos/` | `krutoi_decode.py` — Base64-фрагменты и Виженер ролика `OtMGZtZX22w`. |
| `13-sites-doronin-and-communities/` | `solve_site.py` — `qsn ggith` + ключ `doronin` → `new stage`, проверка `12PSJ+3`. |

Зависимости: Python 3; для видео 1, 3, 4, 10 — `numpy` (и `ffmpeg` для
извлечения кадров/аудио); для проверки PEM — `cryptography`.

См. также:
- `scripts/resource_queue/` — небольшая очередь задач с ограничением CPU;
- `scripts/watch_interesting.sh` — пробуждение/выход при появлении цели,
  нового кандидата, ранга или важного сообщения в чате.

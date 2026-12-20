# Видео 5. «ointofnoretur» (`EB-1yVMK5l8`) → `EpVLMRupVRE`

Пятый ролик цепочки, найденный по ID `EB-1yVMK5l8` из видео 4. Длительность 0:10. Это синий экран с текстом «вы слишком далеко зашли. это уже перебор» и строкой из 14 символов **`EpqVLMZRup2VRE`**. Название — `pointofnoreturn` без первой и последней букв (`p`, `n`).

![Кадр начала видео 5: синий экран и строка EpqVLMZRup2VRE](../images/05-pointofnoreturn/01-frame-start.png)

*Начало ролика (0:00): текст «вы слишком далеко зашли. это уже перебор» и строка `EpqVLMZRup2VRE`.*

![Увеличенная строка EpqVLMZRup2VRE](../images/05-pointofnoreturn/04-string-zoom.png)

*Строка `EpqVLMZRup2VRE` крупным планом (увеличение ×3, кадр 0:05).*

![Схема названия pointofnoreturn → ointofnoretur](../images/05-pointofnoreturn/06-title-pointofnoreturn-scheme.png)

*Название: `pointofnoreturn` без первой и последней букв → `ointofnoretur`.*

## Решение

Убираем каждый 4-й знак справа (4-й, 8-й, 12-й справа; справа налево это `2`, `Z`, `q`; слева направо `qZ2`):

```text
Ep[q]VLM[Z]Rup[2]VRE  →  EpVLMRupVRE
```

![Схема удаления каждого четвёртого знака справа](../images/05-pointofnoreturn/05-delete-every-4th-scheme.png)

*Удаление каждого 4-го знака справа: `q`, `Z`, `2` → `EpVLMRupVRE`.*

«Перебор» — игра слов: 364 способа убрать 3 символа, равномерный шаг даёт рабочий ID. Гипотеза о `p, q, n` из RSA (пропущенные/удалённые буквы) остаётся версией: `q` есть в исходнике, из названия пропали только `p` и `n`; объяснить `Z` и `2` ею пока не удалось.

![Итоговая карточка видео 5](../images/05-pointofnoreturn/07-decoding-summary.png)

*Итог видео 5: `pointofnoreturn` → `ointofnoretur`, строка `EpqVLMZRup2VRE` → `EpVLMRupVRE` (`https://youtu.be/EpVLMRupVRE`).*

Итог: **`EpVLMRupVRE`** → <https://youtu.be/EpVLMRupVRE>.

## Проверки и связь со следующим видео

- 299 статичных кадров; скрытых кадров, QR и LSB-сообщений нет. Аудио — тональный дрон, ключей/PEM/`nA` нет.
- ID ведёт на видео 6 — [«поздравляем»](6-pozdravlyaem.md).
- Подробности медиа/аудио — в [`../03-media-audio-side-branches.md`](../03-media-audio-side-branches.md); хронология — в [`../06-timeline-and-status.md`](../06-timeline-and-status.md); общий индекс — в [`../README.md`](../README.md) и [`../00-video-dossiers.md`](../00-video-dossiers.md).

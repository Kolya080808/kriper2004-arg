#!/usr/bin/env python3
"""Видео 10 «Штаб-квартира 20-04»: Морзе на несущей 883 Гц (русские буквы).

В аудио DVR itag 140 идут отдельные всплески: точка ~0.075–0.082 с, тире ~0.23 с,
буквенные паузы ~0.22 с. Найдены слова ГДЕ, ВЕК, УХО, НОС, МИР, ДОМ, ЛЕС, ЛУЧ,
НОЖ. Скрипт детектирует импульсы на `--freq` и декодирует их русской азбукой.

Подготовка аудио:
    ffmpeg -i audio.m4a -ac 1 -ar 44100 audio.wav
Запуск:
    python3 decode_morse_883.py audio.wav --freq 883
Требуется numpy.
"""
import argparse
import wave

import numpy as np

RU_MORSE = {
    ".-": "А", "-...": "Б", ".--": "В", "--.": "Г", "-..": "Д", ".": "Е",
    "...-": "Ж", "--..": "З", "..": "И", "-.-": "К", ".-..": "Л", "--": "М",
    "-.": "Н", "---": "О", ".--.": "П", ".-.": "Р", "...": "С", "-": "Т",
    "..-": "У", "..-.": "Ф", "....": "Х", "-.-.": "Ц", "---.": "Ч",
    "----": "Ш", "--.-": "Щ", "-.--": "Ы", "-..-": "Ь", "..-..": "Э",
    "..--": "Ю", ".-.-": "Я",
    "----.": "9", "-....-": "-",
}


def read_mono_wav(path):
    with wave.open(path, "rb") as w:
        sr, ch, width = w.getframerate(), w.getnchannels(), w.getsampwidth()
        raw = w.readframes(w.getnframes())
    if width != 2:
        raise SystemExit("ожидается 16-bit PCM WAV")
    a = np.frombuffer(raw, dtype="<i2").astype(np.float64) / 32768.0
    if ch > 1:
        a = a.reshape(-1, ch).mean(axis=1)
    return sr, a


def detect_and_decode(a, sr, freq, min_dur=0.03, max_dur=0.40):
    t = np.arange(len(a)) / sr
    demod = a * np.exp(-2j * np.pi * freq * t)
    win = max(1, int(0.020 * sr))
    env = np.abs(np.convolve(demod, np.ones(win) / win, mode="same"))
    thr = env.max() * 0.20
    active = env > thr
    idx = np.flatnonzero(active)
    if len(idx) == 0:
        return []
    pulses = []
    st = prev = idx[0]
    for i in idx[1:]:
        if i > prev + int(0.015 * sr):
            pulses.append((st / sr, prev / sr))
            st = i
        prev = i
    pulses.append((st / sr, prev / sr))
    pulses = [(a0, b0) for a0, b0 in pulses if min_dur <= b0 - a0 <= max_dur]
    # группируем в слова по длинным паузам (>= 0.8 c), буквы — по паузам >= 0.14 c
    words, word = [], []
    for i, (a0, b0) in enumerate(pulses):
        dur = b0 - a0
        sym = "." if dur < 0.14 else "-"
        word.append(sym)
        gap = pulses[i + 1][0] - b0 if i + 1 < len(pulses) else 99
        if gap >= 0.14:
            words.append("".join(word))
            word = []
    # разбиваем последовательность букв на слова: если пауза между буквами > 0.8 c
    letters = []
    for code in words:
        letters.append(RU_MORSE.get(code, f"[{code}]"))
    # повторно пройдёмся, чтобы вставить пробелы по паузам между группами
    out, cur = [], []
    letter_codes = []
    tmp = []
    for i, (a0, b0) in enumerate(pulses):
        sym = "." if (b0 - a0) < 0.14 else "-"
        tmp.append(sym)
        gap = pulses[i + 1][0] - b0 if i + 1 < len(pulses) else 99
        if gap >= 0.14:
            letter_codes.append(("".join(tmp), gap))
            tmp = []
    text = ""
    for code, gap in letter_codes:
        text += RU_MORSE.get(code, f"[{code}]")
        if gap > 0.8:
            text += " "
    return text, pulses, letter_codes


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("wav")
    ap.add_argument("--freq", type=float, default=883.0)
    args = ap.parse_args()
    sr, a = read_mono_wav(args.wav)
    text, pulses, letters = detect_and_decode(a, sr, args.freq)
    print(f"freq={args.freq}Hz pulses={len(pulses)}")
    print("codes:", " ".join(c for c, _ in letters))
    print("decoded:", text.strip())


if __name__ == "__main__":
    main()

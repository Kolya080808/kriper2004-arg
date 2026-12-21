#!/usr/bin/env python3
"""Видео 1 «0 0» (LXYMa45krME): декодер первого слоя звука — Морзе на 1000 Гц.

В начале ролика (~0:03–0:09) идут короткие (точка ~22–24 мс) и длинные
(тире ~69–72 мс) импульсы тона 1000 Гц. Они дают строку
`YOUTUBE.COM/WATCH?V=` — префикс ссылки, к которому дальше подставляется ID.

Подготовка аудио (пример):
    ffmpeg -i video.mp4 -ac 1 -ar 44100 -t 12 audio.wav
Запуск:
    python3 solve_morse.py audio.wav --freq 1000 --start 3.0 --end 9.2
Требуется numpy.
"""
import argparse
import wave

import numpy as np

MORSE = {
    ".-": "A", "-...": "B", "-.-.": "C", "-..": "D", ".": "E", "..-.": "F",
    "--.": "G", "....": "H", "..": "I", ".---": "J", "-.-": "K", ".-..": "L",
    "--": "M", "-.": "N", "---": "O", ".--.": "P", "--.-": "Q", ".-.": "R",
    "...": "S", "-": "T", "..-": "U", "...-": "V", ".--": "W", "-..-": "X",
    "-.--": "Y", "--..": "Z", ".-.-.-": ".", "-..-.": "/", "..--..": "?",
    "-...-": "=", "----.": "9", "-....": "6", "....-": "4",
}


def read_mono_wav(path):
    with wave.open(path, "rb") as w:
        sr = w.getframerate()
        ch = w.getnchannels()
        width = w.getsampwidth()
        raw = w.readframes(w.getnframes())
    if width == 2:
        a = np.frombuffer(raw, dtype="<i2").astype(np.float64) / 32768.0
    elif width == 4:
        a = np.frombuffer(raw, dtype="<i4").astype(np.float64) / 2147483648.0
    elif width == 1:
        a = (np.frombuffer(raw, dtype=np.uint8).astype(np.float64) - 128.0) / 128.0
    else:
        raise SystemExit(f"unsupported sample width: {width}")
    if ch > 1:
        a = a.reshape(-1, ch).mean(axis=1)
    return sr, a


def detect_pulses(a, sr, freq, start, end):
    seg = a[int(start * sr):int(end * sr)]
    if len(seg) == 0:
        raise SystemExit("empty audio interval")
    t = np.arange(len(seg)) / sr
    # Переносим тон freq в область постоянного сигнала и сглаживаем.
    demod = seg * np.exp(-2j * np.pi * freq * t)
    win = max(1, int(0.010 * sr))
    kernel = np.ones(win) / win
    env = np.abs(np.convolve(demod, kernel, mode="same"))
    thr = env.max() * 0.25
    active = env > thr
    idx = np.flatnonzero(active)
    if len(idx) == 0:
        raise SystemExit("no pulses detected; try another --freq/--start/--end")
    runs = []
    st = prev = idx[0]
    for i in idx[1:]:
        if i > prev + int(0.015 * sr):
            runs.append((st / sr + start, prev / sr + start))
            st = i
        prev = i
    runs.append((st / sr + start, prev / sr + start))
    return runs


def decode_runs(runs):
    durs = [b - a for a, b in runs]
    unit = min(d for d in durs if d > 0.010)
    marks = []  # (symbol, gap_after)
    for i, ((a, b), d) in enumerate(zip(runs, durs)):
        sym = "." if d < unit * 2.4 else "-"
        gap = runs[i + 1][0] - b if i + 1 < len(runs) else 0.0
        marks.append((sym, gap))
    out = []
    cur = ""
    for i, (sym, gap) in enumerate(marks):
        cur += sym
        is_last = (i == len(marks) - 1)
        if is_last or gap > unit * 2.2:
            out.append(MORSE.get(cur, f"[{cur}]"))
            cur = ""
        if not is_last and gap > unit * 5.0:
            out.append(" ")
    return "".join(out), unit


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("wav", help="WAV-файл с аудиодорожкой ролика")
    ap.add_argument("--freq", type=float, default=1000.0, help="несущая Морзе, Гц")
    ap.add_argument("--start", type=float, default=3.0)
    ap.add_argument("--end", type=float, default=9.2)
    args = ap.parse_args()
    sr, a = read_mono_wav(args.wav)
    runs = detect_pulses(a, sr, args.freq, args.start, args.end)
    text, unit = decode_runs(runs)
    print(f"pulses={len(runs)} unit={unit*1000:.1f}ms")
    for a0, b0 in runs:
        print(f"  {a0:.4f}-{b0:.4f} dur={(b0-a0)*1000:.1f}ms")
    print("decoded:", text)


if __name__ == "__main__":
    main()

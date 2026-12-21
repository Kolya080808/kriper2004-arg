#!/usr/bin/env python3
"""Видео 3 «майнкрафт летс плей серия 666»: двухтональная азбука Морзе.

Точка ~2.25 с, тире ~6.75 с. Все импульсы одной буквы идут на одном тоне:
тон ~127 Гц = строчные/цифры/символ, тон ~197 Гц = заглавные.
Итог: aZF9-KtOEZM (35 импульсов, 15 точек и 20 тире).

Подготовка аудио:
    ffmpeg -i video.mp4 -ac 1 -ar 8000 audio.wav
Запуск:
    python3 solve_dual_tone_morse.py audio.wav
Требуется numpy.
"""
import argparse
import wave

import numpy as np

MORSE = {
    ".-": "a", "-...": "b", "-.-.": "c", "-..": "d", ".": "e", "..-.": "f",
    "--.": "g", "....": "h", "..": "i", ".---": "j", "-.-": "k", ".-..": "l",
    "--": "m", "-.": "n", "---": "o", ".--.": "p", "--.-": "q", ".-.": "r",
    "...": "s", "-": "t", "..-": "u", "...-": "v", ".--": "w", "-..-": "x",
    "-.--": "y", "--..": "z", "----.": "9", "-....-": "-",
}


def read_mono_wav(path):
    with wave.open(path, "rb") as w:
        sr, ch, width = w.getframerate(), w.getnchannels(), w.getsampwidth()
        raw = w.readframes(w.getnframes())
    if width != 2:
        raise SystemExit("ожидается 16-bit PCM WAV; конвертируйте через ffmpeg")
    a = np.frombuffer(raw, dtype="<i2").astype(np.float64) / 32768.0
    if ch > 1:
        a = a.reshape(-1, ch).mean(axis=1)
    return sr, a


def detect_events(a, sr, low, high, hop=0.10, win_s=0.50):
    """Возвращает список (start, end, tone_low_or_high) для импульсов тона."""
    n = max(1, int(win_s * sr))
    hop_n = max(1, int(hop * sr))
    t = np.arange(n) / sr
    kl = np.exp(-2j * np.pi * low * t)
    kh = np.exp(-2j * np.pi * high * t)
    pl, ph, centers = [], [], []
    for i in range(0, len(a) - n + 1, hop_n):
        seg = a[i:i + n]
        pl.append(abs(np.dot(seg, kl)) / n)
        ph.append(abs(np.dot(seg, kh)) / n)
        centers.append((i + n / 2) / sr)
    pl, ph, centers = np.array(pl), np.array(ph), np.array(centers)
    mx = np.maximum(pl, ph)
    if len(mx) == 0:
        return []
    floor = max(float(np.percentile(mx, 20)), 1e-6)
    thr = max(floor * 8.0, float(mx.max()) * 0.15)
    labels = []
    for i in range(len(mx)):
        if mx[i] < thr:
            labels.append(None)
        else:
            labels.append("high" if ph[i] > pl[i] else "low")
    runs = []
    i = 0
    while i < len(labels):
        if labels[i] is None:
            i += 1
            continue
        j = i
        while j + 1 < len(labels) and labels[j + 1] == labels[i]:
            j += 1
        start = max(0.0, centers[i] - win_s / 2)
        end = centers[j] + win_s / 2
        runs.append([start, end, labels[i]])
        i = j + 1
    # склеиваем короткие разрывы < 0.7 c внутри одного импульса/тона
    merged = []
    for r in runs:
        if merged and r[2] == merged[-1][2] and r[0] - merged[-1][1] < 0.7:
            merged[-1][1] = r[1]
        else:
            merged.append(r)
    # отбрасываем слишком короткие шумовые всплески (< 1 c)
    return [r for r in merged if r[1] - r[0] >= 1.0]


def decode_events(events):
    if not events:
        return ""
    durs = [e[1] - e[0] for e in events]
    unit = min(durs)
    letters = []
    cur_syms = []
    cur_tones = []
    prev_end = None
    for k, (t0, t1, tone) in enumerate(events):
        if prev_end is not None and t0 - prev_end > unit * 2.0:
            letters.append(("".join(cur_syms), cur_tones))
            cur_syms, cur_tones = [], []
        cur_syms.append("." if (t1 - t0) < unit * 2.2 else "-")
        cur_tones.append(tone)
        prev_end = t1
    if cur_syms:
        letters.append(("".join(cur_syms), cur_tones))
    out = []
    for code, tones in letters:
        ch = MORSE.get(code, f"[{code}]")
        if tones and sum(1 for x in tones if x == "high") * 2 >= len(tones):
            ch = ch.upper()
        out.append(ch)
    return "".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("wav")
    ap.add_argument("--low", type=float, default=127.0)
    ap.add_argument("--high", type=float, default=197.0)
    args = ap.parse_args()
    sr, a = read_mono_wav(args.wav)
    events = detect_events(a, sr, args.low, args.high)
    text = decode_events(events)
    print("events:")
    for t0, t1, tone in events:
        print(f"  {t0:7.2f}-{t1:7.2f} dur={t1-t0:5.2f}s tone={args.low if tone == 'low' else args.high:.0f}Hz")
    print("count:", len(events))
    print("decoded:", text)
    print("url: https://youtu.be/" + text)


if __name__ == "__main__":
    main()

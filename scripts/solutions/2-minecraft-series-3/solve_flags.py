#!/usr/bin/env python3
"""Видео 2 «майнкрафт летс плей серия 3»: негативная вставка с флагами.

Кадры 17437–17439 при 29.97 fps — это 9:41.815–9:41.915. Вставка сохранена
в негативе; после инверсии цветов видны 11 элементов в трёх рядах:
Fiji, Egypt, ∞, Tunisia / 0, Tanzania, Vanuatu, Palau / Indonesia, Qatar, 0.
Берём первую букву английского названия страны, регистр задаёт высота флага,
а `∞`, повёрнутая на 90°, даёт `8`.

Пример извлечения кадра (нужен ffmpeg):
    python3 solve_flags.py --video input.mp4 --time 581.815 --out inverted.png
Проверка таблицы без видео:
    python3 solve_flags.py
"""
import argparse
import subprocess

ROWS = [
    [("Fiji", False), ("Egypt", True), ("∞", None), ("Tunisia", False)],
    [("0", None), ("Tanzania", True), ("Vanuatu", True), ("Palau", True)],
    [("Indonesia", False), ("Qatar", False), ("0", None)],
]


def decode_rows(rows=ROWS):
    out = []
    for row in rows:
        for value, upper in row:
            if value == "∞":
                out.append("8")
            elif value == "0":
                out.append("0")
            else:
                ch = value[0]
                out.append(ch.upper() if upper else ch.lower())
    return "".join(out)


def extract_inverted(video, time_s, out_path):
    cmd = [
        "ffmpeg", "-v", "error", "-y", "-ss", f"{time_s:.3f}", "-i", video,
        "-frames:v", "1", "-vf", "negate", out_path,
    ]
    subprocess.run(cmd, check=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--video", help="видео 2 (nZTLI2PK0fE)")
    ap.add_argument("--time", type=float, default=581.815)
    ap.add_argument("--out", default="insert_inverted.png")
    args = ap.parse_args()
    if args.video:
        extract_inverted(args.video, args.time, args.out)
        print("saved:", args.out)
    answer = decode_rows()
    print("decoded:", answer)
    print("url: https://youtu.be/" + answer)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Видео 6 «поздравляем» (EpVLMRupVRE): последний кадр №899 и ID.

В ролике 900 кадров (0–899, 29.97 fps). Кадр 899 (~29.9966 с) — одиночная
смена сцены на дом с 11 предметами и четырьмя смайликами PETQ. Обычный плеер
часто не доходит до него при перемотке.

Пример:
    python3 lastframe.py --video input.mp4 --out frame899.png
    python3 lastframe.py --video input.mp4 --frame 899 --out frame899.png
    python3 lastframe.py --decode-only
"""
import argparse
import json
import subprocess

OBJECTS = [
    ("ржавый шкаф", "m"),
    ("знак P", "P"),
    ("почтовый ящик", "E"),
    ("шланг", "s"),
    ("мячик с полосой", "-"),
    ("дверь с буквой T", "T"),
    ("лейка", "d"),
    ("кружка", "m"),
    ("телевизор с помехами", "d"),
    ("банка с кольцом", "Q"),
    ("воздушный змей", "k"),
]


def probe_nb_frames(video):
    out = subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-count_frames", "-show_entries", "stream=nb_read_frames",
        "-of", "json", video,
    ], text=True)
    data = json.loads(out)
    return int(data["streams"][0]["nb_read_frames"])


def extract_frame(video, frame, out):
    vf = f"select=eq(n\\,{frame})"
    subprocess.run([
        "ffmpeg", "-v", "error", "-y", "-i", video, "-vf", vf,
        "-vsync", "0", "-frames:v", "1", out,
    ], check=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--video")
    ap.add_argument("--frame", type=int, default=899)
    ap.add_argument("--out", default="frame899.png")
    ap.add_argument("--decode-only", action="store_true")
    args = ap.parse_args()
    if args.video and not args.decode_only:
        n = probe_nb_frames(args.video)
        print("frames:", n, "last index:", n - 1)
        fr = args.frame if args.frame >= 0 else n + args.frame
        extract_frame(args.video, fr, args.out)
        print("saved:", args.out, "frame index:", fr)
    text = "".join(ch for _, ch in OBJECTS)
    print("objects:")
    for name, ch in OBJECTS:
        print(f"  {name:22s} -> {ch}")
    print("decoded:", text)
    print("url: https://youtu.be/" + text)


if __name__ == "__main__":
    main()

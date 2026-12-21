#!/usr/bin/env python3
"""Видео 4 «часовой 0» (aZF9-KtOEZM): максимум яркости за 108 000 кадров.

Ролик длится 1:00:00 (108 000 кадров 1280×720, 30 fps), почти всё поле чёрное.
Для каждого пикселя берётся максимум яркости за все кадры; при пороге 80
проявляются лицо-аватар и адрес `EB-1yVMK5l8` (H.264 itag 136 даёт чистую
маску, AV1 теряет часть точек).

Запуск:
    python3 max_brightness.py --video input_720p.mp4 --out max_map.png
Или из уже декодированного серого потока (1280×720, по кадру):
    ffmpeg -i input.mp4 -vf scale=1280:720 -f rawvideo -pix_fmt gray - \
      | python3 max_brightness.py --raw-gray 1280x720 --out max_map.png
Требуется numpy; Pillow нужен только для PNG (иначе пишется PGM).
"""
import argparse
import subprocess
import sys

import numpy as np


def save_image(arr, path):
    arr = np.clip(arr, 0, 255).astype(np.uint8)
    h, w = arr.shape
    try:
        from PIL import Image
        Image.fromarray(arr, mode="L").save(path)
        return
    except Exception:
        pass
    if not path.lower().endswith(".pgm"):
        path = path.rsplit(".", 1)[0] + ".pgm"
    with open(path, "wb") as f:
        f.write(f"P5\n{w} {h}\n255\n".encode())
        f.write(arr.tobytes())
    print("Pillow unavailable; wrote PGM:", path, file=sys.stderr)


def iter_frames(video, raw_size):
    if raw_size:
        w, h = map(int, raw_size.lower().split("x"))
        stream = sys.stdin.buffer
        n = w * h
        while True:
            buf = stream.read(n)
            if len(buf) < n:
                break
            yield np.frombuffer(buf, dtype=np.uint8).reshape(h, w)
        return
    if not video:
        raise SystemExit("нужен --video или --raw-gray WxH")
    w, h = 1280, 720
    p = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-i", video, "-vf", f"scale={w}:{h}",
         "-f", "rawvideo", "-pix_fmt", "gray", "-"],
        stdout=subprocess.PIPE,
    )
    n = w * h
    try:
        while True:
            buf = p.stdout.read(n)
            if len(buf) < n:
                break
            yield np.frombuffer(buf, dtype=np.uint8).reshape(h, w)
    finally:
        p.stdout.close()
        p.wait()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--video", help="видео 4 в H.264 (720p)")
    ap.add_argument("--raw-gray", help="WxH читать серый поток из stdin")
    ap.add_argument("--out", default="max_map.png")
    ap.add_argument("--threshold", type=int, default=80)
    ap.add_argument("--max-frames", type=int, default=0, help="0 = все кадры")
    args = ap.parse_args()
    maxi = None
    count = 0
    for frame in iter_frames(args.video, args.raw_gray):
        if maxi is None:
            maxi = frame.copy()
        else:
            np.maximum(maxi, frame, out=maxi)
        count += 1
        if count % 5000 == 0:
            print(f"processed {count} frames", file=sys.stderr, flush=True)
        if args.max_frames and count >= args.max_frames:
            break
    if maxi is None:
        raise SystemExit("кадры не прочитаны")
    mask = np.where(maxi >= args.threshold, 255, 0).astype(np.uint8)
    save_image(mask, args.out)
    print(f"frames={count} max_of_max={int(maxi.max())} "
          f"pixels_above_threshold={int((maxi >= args.threshold).sum())} out={args.out}")


if __name__ == "__main__":
    main()

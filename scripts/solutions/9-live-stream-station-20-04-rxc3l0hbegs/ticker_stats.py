#!/usr/bin/env python3
"""Видео 9 «station 20-04»: анализ длинного Base64-тикера и фраз.

Декодирует Base64-строку из файла/аргумента (например, полный тикер 3816
символов из docs/9-live-stream-station-20-04-rxc3l0hbegs.md), печатает длину,
SHA-256 строки и байтов, энтропию Шеннона, χ², число уникальных байт и проверяет
наличие типовых сигнатур (UTF-8, PEM, URL, nA, маркер, gzip/zip/PNG).

Пример:
    python3 ticker_stats.py --file ticker.txt
    python3 ticker_stats.py --b64 "MjA0"
    python3 ticker_stats.py --phrases
"""
import argparse
import base64
import hashlib
import math
import re


def analyze(text):
    s = re.sub(r"\s+", "", text)
    print("base64_len:", len(s), "mod4:", len(s) % 4)
    print("sha256_string:", hashlib.sha256(s.encode()).hexdigest())
    try:
        data = base64.b64decode(s, validate=True)
    except Exception as exc:
        raise SystemExit(f"invalid base64: {exc}")
    print("decoded_bytes:", len(data))
    print("sha256_bytes:", hashlib.sha256(data).hexdigest())
    counts = [0] * 256
    for b in data:
        counts[b] += 1
    n = len(data) or 1
    ent = -sum((c / n) * math.log2(c / n) for c in counts if c)
    exp = n / 256.0
    chi2 = sum((c - exp) ** 2 / exp for c in counts)
    print(f"entropy: {ent:.5f} bits/byte  unique_bytes: {sum(1 for c in counts if c)}  chi2: {chi2:.1f}")
    print("hex_head:", data[:64].hex())
    print("hex_tail:", data[-64:].hex())
    markers = {
        "utf8": data.decode("utf-8", errors="ignore").isprintable(),
        "pem": b"BEGIN" in data or b"PRIVATE" in data,
        "url": b"http" in data or b"t.me" in data,
        "nA": bytes.fromhex("a202adab") in data,
        "marker": b"KICrat" in data or b"AoGBA" in data,
        "gzip": data[:2] == b"\x1f\x8b",
        "zip": data[:2] == b"PK",
        "png": data[:8] == b"\x89PNG\r\n\x1a\n",
    }
    print("markers:", markers)
    if len(data) <= 200:
        print("text:", data.decode("utf-8", errors="replace"))


PHRASES = [
    "MjA0",
    "QWxwaGEg",
    "0JDQutGC0LjQstCw0YbQuNGPINGC0LXRgdGC0LjRgNC+0LLRidC40LrQsNC80Lgg0LrQvtC80L/RjNGO0YLQtdGA0LAg0YPRgdC/0LXRiNC90LAu",
    "0JLQvtGB0YHRgtCw0L3QvtCy0LvQtdC90LjQtSDRgdGC0LDQvdGG0LjQuSDQv9GA0L7QuNC30L7QudC00LXRgiDQsiDQsdC70LjQttCw0LnRiNC10LUg0LLRgNC10LzRjy4g0JrQvtC0IDIwNC4=",
    "0JjRgdC/0L7Qu9GM0LfRg9C50YLQtSDQutC70Y7RhyDQv9C+0YLQvtC60LAg0LTQu9GPINCw0LrRgtC40LLQsNGG0LjQuC4=",
    "0Jgg0L3QtSDRg9GF0L7QtODQuLg==",
]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--file")
    ap.add_argument("--b64")
    ap.add_argument("--phrases", action="store_true", help="декодировать короткие фразы из видео 9")
    args = ap.parse_args()
    if args.phrases:
        for s in PHRASES:
            data = base64.b64decode(s)
            print(s[:20] + ("…" if len(s) > 20 else ""), "=>", data.hex(), "=>", data.decode("utf-8", "replace"))
        return
    if args.file:
        analyze(open(args.file, encoding="utf-8").read())
    elif args.b64:
        analyze(args.b64)
    else:
        ap.error("укажите --file, --b64 или --phrases")


if __name__ == "__main__":
    main()

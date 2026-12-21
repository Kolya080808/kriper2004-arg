#!/usr/bin/env python3
"""Видео 8: проверка ключа из карточки стрима после homoglyph-замены.

На стриме `KcUNjUUsIWc` строчная латинская `k` в Base64 заменена кириллической
`к` (U+043A), плюс могут встречаться похожие буквы. Скрипт чистит Base64/PEM,
собирает PEM, проверяет p·q=n, gcd(n, nA) и пытается OAEP-SHA-256 расшифровать
целевой шифротекст. Ключ №1 `9cb3ff77…` и остальные карточки — обманки:
скрипт покажет `n == nA: False`, `gcd: 1`, `OAEP: FAIL`.

Примеры:
    python3 card_key_check.py --pem card.txt
    python3 card_key_check.py --b64 card_b64.txt --out recovered.pem
Требуется cryptography для проверки PEM; без неё скрипт просто сохранит PEM.
"""
import argparse
import base64
import hashlib
import math
import re

NA_HEX = (
    "a202adab54b18f3db7ee00deaa4c88a5629e39ad6ce84595c0f581bd8644a539"
    "6b1bc0ba3df054280fb44b3512c4390b44b32a387442ca70cbb1c98a435049c0"
    "6a1247b20efa0e68406fa4a02273bddf62c55a0c6e954f4e5ec69a15d554f9d9"
    "6fafebdae0d217aa58f2ac8e8b4443657402bb3048374a3b1844d65d9df3f07f"
)
CT_B64 = (
    "CiDCtRTjlqBj7ambkFrznmadXloFrzeCJxffEM7F5/TEzIFOkaMbM1Wazc6Hp46c"
    "Ov3aZNzV/R4T0QNzGjlSlqD+n4q2Yvl9CGJ1/jOk+w83pNpLjRjVu+byRM7m9kb5"
    "L9g2wx5aQxCQyNHSoFX9mxHWGJC1dkKTyh5AqiqG+ek="
)
E = 65537
TRANSLATE = str.maketrans({
    "к": "k", "К": "K", "О": "O", "о": "o", "А": "A", "а": "a",
    "Е": "E", "е": "e", "С": "C", "с": "c", "Х": "X", "х": "x",
    "В": "B", "в": "b", "Р": "P", "р": "p", "М": "M", "м": "m",
    "Т": "T", "т": "t", "Н": "H", "н": "h",
})


def clean_base64(text):
    text = text.translate(TRANSLATE)
    text = re.sub(r"-----(BEGIN|END) [^-]+-----", "", text)
    return re.sub(r"[^A-Za-z0-9+/=]", "", text)


def oaep_decode(em):
    hlen = 32
    masked_seed, masked_db = em[1:33], em[33:]
    def mgf1(seed, length):
        out = bytearray()
        c = 0
        while len(out) < length:
            out.extend(hashlib.sha256(seed + c.to_bytes(4, "big")).digest())
            c += 1
        return bytes(out[:length])
    seed = bytes(a ^ b for a, b in zip(masked_seed, mgf1(masked_db, hlen)))
    db = bytes(a ^ b for a, b in zip(masked_db, mgf1(seed, len(masked_db))))
    if em[0] != 0 or db[:32] != hashlib.sha256(b"").digest():
        raise ValueError("OAEP decode failed")
    rest = db[32:]
    idx = 0
    while idx < len(rest) and rest[idx] == 0:
        idx += 1
    if idx >= len(rest) or rest[idx] != 1:
        raise ValueError("OAEP delimiter not found")
    return rest[idx + 1:]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--pem", help="файл с PEM/текстом карточки")
    ap.add_argument("--b64", help="файл с Base64-телом (без BEGIN/END)")
    ap.add_argument("--out", default="recovered.pem")
    args = ap.parse_args()
    src = args.pem or args.b64
    if not src:
        raise SystemExit("укажите --pem или --b64")
    raw = open(src, encoding="utf-8", errors="replace").read()
    b64 = clean_base64(raw)
    if len(b64) % 4:
        b64 += "=" * (4 - len(b64) % 4)
    lines = [b64[i:i + 64] for i in range(0, len(b64), 64)]
    pem = "-----BEGIN PRIVATE KEY-----\n" + "\n".join(lines) + "\n-----END PRIVATE KEY-----\n"
    open(args.out, "w", encoding="utf-8").write(pem)
    print("saved:", args.out, "b64_len:", len(b64))
    try:
        from cryptography.hazmat.primitives import serialization
        key = serialization.load_pem_private_key(pem.encode(), password=None)
    except Exception as exc:
        print("PEM parse failed:", exc)
        return
    nums = key.private_numbers()
    n = nums.public_numbers.n
    e = nums.public_numbers.e
    nA = int(NA_HEX, 16)
    ct = base64.b64decode(CT_B64)
    print("bits:", n.bit_length(), "e:", e)
    print("p*q == n:", nums.p * nums.q == n)
    print("modulus hex:", format(n, "x"))
    print("modulus sha256:", hashlib.sha256(n.to_bytes(128, "big")).hexdigest())
    print("n == nA:", n == nA)
    print("gcd(n, nA):", math.gcd(n, nA))
    print("target marker present:", "KICratUsY89t+4A" in raw or b64.startswith("AoGBAKICratUsY89t+4A"))
    try:
        k = (n.bit_length() + 7) // 8
        em = pow(int.from_bytes(ct, "big"), nums.d, n).to_bytes(k, "big")
        msg = oaep_decode(em)
        print("OAEP decrypt of rsa-end.txt: OK ->", msg.decode("utf-8", "replace"))
    except Exception as exc:
        print("OAEP decrypt of rsa-end.txt: FAIL:", exc)


if __name__ == "__main__":
    main()

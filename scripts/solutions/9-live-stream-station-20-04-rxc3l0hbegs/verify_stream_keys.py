#!/usr/bin/env python3
"""Видео 9: проверка четырёх PEM-ключей со стрима RXC3l0hbegs.

Ключи `LG6-208`, `VU5-433`, `6HI-364`, `#002397` — валидные RSA-1024 PKCS#8,
но не цель: их модули не равны nA, gcd=1, OAEP-SHA-256 к rsa-end.txt не проходит.
Скрипт принимает пути к PEM-файлам (полные PEM-блоки есть в docs/9-...md).

Пример:
    python3 verify_stream_keys.py *.pem
Требуется cryptography.
"""
import argparse
import base64
import hashlib
import math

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


def oaep_decode(em):
    masked_seed, masked_db = em[1:33], em[33:]
    def mgf1(seed, length):
        out, c = bytearray(), 0
        while len(out) < length:
            out.extend(hashlib.sha256(seed + c.to_bytes(4, "big")).digest())
            c += 1
        return bytes(out[:length])
    seed = bytes(a ^ b for a, b in zip(masked_seed, mgf1(masked_db, 32)))
    db = bytes(a ^ b for a, b in zip(masked_db, mgf1(seed, len(masked_db))))
    if em[0] != 0 or db[:32] != hashlib.sha256(b"").digest():
        raise ValueError("bad leading byte / lHash")
    rest = db[32:]
    idx = 0
    while idx < len(rest) and rest[idx] == 0:
        idx += 1
    if idx >= len(rest) or rest[idx] != 1:
        raise ValueError("delimiter 0x01 not found")
    return rest[idx + 1:]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("pems", nargs="+")
    args = ap.parse_args()
    try:
        from cryptography.hazmat.primitives import serialization
    except Exception:
        raise SystemExit("нужен пакет cryptography")
    nA = int(NA_HEX, 16)
    ct = base64.b64decode(CT_B64)
    for path in args.pems:
        raw = open(path, "rb").read()
        key = serialization.load_pem_private_key(raw, password=None)
        nums = key.private_numbers()
        n, e, p, q, d = nums.public_numbers.n, nums.public_numbers.e, nums.p, nums.q, nums.d
        b64 = base64.b64encode(n.to_bytes(128, "big")).decode()
        print(f"=== {path}")
        print("  der_prefix_b64:", base64.b64encode(b"\x02\x81\x81\x00" + n.to_bytes(128, "big")).decode()[:32])
        print("  modulus_hex:", format(n, "x"))
        print("  p*q==n:", p * q == n, " e:", e, " b64_prefix:", b64[:20])
        print("  pem_sha256:", hashlib.sha256(raw).hexdigest())
        print("  n==nA:", n == nA, " gcd(n,nA):", math.gcd(n, nA))
        print("  nA mod n == 0:", nA % n == 0)
        try:
            k = (n.bit_length() + 7) // 8
            em = pow(int.from_bytes(ct, "big"), d, n).to_bytes(k, "big")
            print("  OAEP:", oaep_decode(em))
        except Exception as exc:
            print("  OAEP: FAIL:", exc)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Видео 7 «конец» (mPEs-TdmdQk): проверка nA, маркера, ловушки nD и OAEP.

Что делает скрипт:
  * печатает параметры nA (1024 бита), SHA-256, nA mod 3, начало модуля;
  * показывает, что маркер `AoGBAKICratUsY89t+4A` — это ASN.1-заголовок +
    первые 11 байт nA, а не независимая подсказка;
  * строит ложный `nD = nA + 19·2^399` (чтение O→0) и проверяет gcd(nA,nD);
  * проверяет PEM-ключи-обманки: p·q=n, gcd(n, nA), попытку OAEP-SHA-256
    расшифровать целевой шифротекст (должна не проходить);
  * при `--factor p` (если p найден) расшифровывает `rsa-end.txt`: RSA-OAEP
    SHA-256 / MGF1-SHA-256 / пустая метка и печатает plaintext;
  * по желанию `--fermat N` / `--rho N` — быстрые проверки близких простых
    и Pollard rho (для случайного RSA-1024 это лишь демонстрация, не решение).

Примеры:
    python3 rsa_check.py --checks
    python3 rsa_check.py --pem decoy.pem
    python3 rsa_check.py --factor <p_hex_or_dec>
    python3 rsa_check.py --rsa-file rsa-end.txt --pem decoy.pem
Для --pem нужен пакет cryptography (или только стандартная библиотека для
режима --factor).
"""
import argparse
import base64
import hashlib
import math
import sys

NA_HEX = (
    "a202adab54b18f3db7ee00deaa4c88a5629e39ad6ce84595c0f581bd8644a539"
    "6b1bc0ba3df054280fb44b3512c4390b44b32a387442ca70cbb1c98a435049c0"
    "6a1247b20efa0e68406fa4a02273bddf62c55a0c6e954f4e5ec69a15d554f9d9"
    "6fafebdae0d217aa58f2ac8e8b4443657402bb3048374a3b1844d65d9df3f07f"
)
CIPHER_B64 = (
    "CiDCtRTjlqBj7ambkFrznmadXloFrzeCJxffEM7F5/TEzIFOkaMbM1Wazc6Hp46c"
    "Ov3aZNzV/R4T0QNzGjlSlqD+n4q2Yvl9CGJ1/jOk+w83pNpLjRjVu+byRM7m9kb5"
    "L9g2wx5aQxCQyNHSoFX9mxHWGJC1dkKTyh5AqiqG+ek="
)
E = 65537
MARKER = "AoGBAKICratUsY89t+4A"
LABEL = b""


def parse_rsa_file(path):
    lines = open(path, encoding="utf-8").read().splitlines()
    n_hex, ct_lines = None, None
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if s.lower().startswith("n (hex)") or s.lower().startswith("n_hex"):
            parts = []
            i += 1
            while i < len(lines) and lines[i].strip() and all(c in "0123456789abcdefABCDEF" for c in lines[i].strip()):
                parts.append(lines[i].strip())
                i += 1
            n_hex = "".join(parts)
            continue
        if s.lower().startswith("ciphertext"):
            parts = []
            i += 1
            while i < len(lines) and lines[i].strip():
                parts.append(lines[i].strip())
                i += 1
            ct_lines = "".join(parts)
            continue
        i += 1
    if not n_hex or not ct_lines:
        raise SystemExit("не удалось разобрать n/ciphertext из " + path)
    return int(n_hex, 16), base64.b64decode(ct_lines), ct_lines


def mgf1_sha256(seed, length):
    out = bytearray()
    counter = 0
    while len(out) < length:
        out.extend(hashlib.sha256(seed + counter.to_bytes(4, "big")).digest())
        counter += 1
    return bytes(out[:length])


def oaep_decode(em):
    hlen = 32
    k = len(em)
    lhash = hashlib.sha256(LABEL).digest()
    if k < 2 * hlen + 2:
        raise ValueError("encoded message too short")
    if em[0] != 0:
        raise ValueError(f"bad leading byte {em[0]}")
    masked_seed = em[1:1 + hlen]
    masked_db = em[1 + hlen:]
    seed = bytes(a ^ b for a, b in zip(masked_seed, mgf1_sha256(masked_db, hlen)))
    db = bytes(a ^ b for a, b in zip(masked_db, mgf1_sha256(seed, k - hlen - 1)))
    if db[:hlen] != lhash:
        raise ValueError("OAEP lHash mismatch")
    rest = db[hlen:]
    idx = 0
    while idx < len(rest) and rest[idx] == 0:
        idx += 1
    if idx >= len(rest) or rest[idx] != 1:
        raise ValueError("OAEP delimiter 0x01 not found")
    return rest[idx + 1:]


def rsa_oaep_decrypt(n, d, ct):
    k = (n.bit_length() + 7) // 8
    m = pow(int.from_bytes(ct, "big"), d, n)
    return oaep_decode(m.to_bytes(k, "big"))


def is_probable_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n == p:
            return True
        if n % p == 0:
            return False
    d, s = n - 1, 0
    while d % 2 == 0:
        s += 1
        d //= 2
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43):
        if a >= n:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def print_checks(n, ct):
    nb = n.to_bytes((n.bit_length() + 7) // 8, "big")
    print(f"n bits: {n.bit_length()}  e: {E}  ct bytes: {len(ct)}")
    print("nA hex:", format(n, "x"))
    print("SHA-256(big-endian n):", hashlib.sha256(nb).hexdigest())
    print("n mod 3:", n % 3, "(настоящий nA не делится на 3)")
    der_prefix = b"\x02\x81\x81\x00" + nb
    marker_full = base64.b64encode(der_prefix).decode().rstrip("=")
    print("marker decoded:", base64.b64decode(MARKER + "==").hex())
    print("marker is prefix of nA:", marker_full.startswith(MARKER))
    nD = n + 19 * (1 << 399)
    print("nD = nA + 19*2^399; gcd(nA,nD):", math.gcd(n, nD))
    print("nD mod 3:", nD % 3)
    print("ct < n:", int.from_bytes(ct, "big") < n)


def check_pem(path, nA, ct):
    try:
        from cryptography.hazmat.primitives import serialization
    except Exception:
        raise SystemExit("для --pem нужен пакет cryptography")
    key = serialization.load_pem_private_key(open(path, "rb").read(), password=None)
    nums = key.private_numbers()
    n = nums.public_numbers.n
    e = nums.public_numbers.e
    p, q, d = nums.p, nums.q, nums.d
    nb = n.to_bytes(128, "big")
    prefix = base64.b64encode(b"\x02\x81\x81\x00" + nb).decode()[:30]
    print(f"--- {path}")
    print("  bits:", n.bit_length(), "e:", e)
    print("  p*q == n:", p * q == n)
    print("  openssl-style key consistency:", pow(pow(2, e, n), d, n) == 2)
    print("  modulus prefix:", prefix, "n hex start:", format(n, "x")[:32])
    print("  n == nA:", n == nA)
    print("  gcd(n, nA):", math.gcd(n, nA))
    try:
        msg = rsa_oaep_decrypt(n, d, ct)
        print("  OAEP decrypt of rsa-end.txt: OK ->", msg.decode("utf-8", "replace"))
    except Exception as exc:
        print("  OAEP decrypt of rsa-end.txt: FAIL:", exc)


def fermat(n, iterations):
    a = math.isqrt(n) + 1
    for i in range(iterations):
        b2 = a * a - n
        b = math.isqrt(b2)
        if b * b == b2:
            g = math.gcd(a - b, n)
            if 1 < g < n:
                return g
        a += 1
    return None


def pollard_rho(n, iterations):
    if n % 2 == 0:
        return 2
    x = y = 2
    c = 1
    d = 1
    for _ in range(iterations):
        x = (x * x + c) % n
        y = (y * y + c) % n
        y = (y * y + c) % n
        d = math.gcd(abs(x - y), n)
        if 1 < d < n:
            return d
        if d == n:
            return None
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rsa-file", help="файл вида rsa-end.txt (n hex + Base64 ciphertext)")
    ap.add_argument("--checks", action="store_true", help="печать базовых проверок nA/маркера/nD")
    ap.add_argument("--pem", action="append", default=[], help="PEM приватного ключа для проверки")
    ap.add_argument("--factor", help="найденный множитель p (hex или dec)")
    ap.add_argument("--fermat", type=int, default=0, help="число шагов Ферма от sqrt(n)")
    ap.add_argument("--rho", type=int, default=0, help="число итераций Pollard rho")
    args = ap.parse_args()
    if args.rsa_file:
        n, ct, _ = parse_rsa_file(args.rsa_file)
    else:
        n = int(NA_HEX, 16)
        ct = base64.b64decode(CIPHER_B64)
    if args.checks or not (args.pem or args.factor or args.fermat or args.rho):
        print_checks(n, ct)
    for p in args.pem:
        check_pem(p, n, ct)
    if args.fermat:
        g = fermat(n, args.fermat)
        print(f"fermat {args.fermat}:", "factor=" + str(g) if g else "no factor")
    if args.rho:
        g = pollard_rho(n, args.rho)
        print(f"rho {args.rho}:", "factor=" + str(g) if g else "no factor")
    if args.factor:
        p = int(args.factor, 0)
        if n % p:
            raise SystemExit("p не делит n")
        q = n // p
        if not (is_probable_prime(p) and is_probable_prime(q)):
            print("warning: p/q не прошли Miller-Rabin", file=sys.stderr)
        lam = math.lcm(p - 1, q - 1)
        d = pow(E, -1, lam)
        msg = rsa_oaep_decrypt(n, d, ct)
        print("FACTOR FOUND")
        print("p =", format(p, "x"))
        print("q =", format(q, "x"))
        print("d =", format(d, "x"))
        print("plaintext bytes:", msg.hex())
        print("plaintext text:", msg.decode("utf-8", "replace"))


if __name__ == "__main__":
    main()

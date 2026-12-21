#!/usr/bin/env python3
"""Видео 10: разбор фрагмента ключа из официального Telegram t.me/krip204.

5 строк по 32 символа Base32 = 160 символов -> 100 байт DER. Это начало
800-байтного EncryptedPrivateKeyInfo (PKCS#8): SEQUENCE 30 82 03 1c,
OID PBES2 1.2.840.113549.1.5.13, OID PBKDF2 1.2.840.113549.1.5.12,
OCTET STRING salt 70 байт (видны 62). Остальные 700 байт и пароль отсутствуют.

Запуск:
    python3 keypart_pbes2.py                 # разобрать точные 5 строк из поста /2
    python3 keypart_pbes2.py --file lines.txt
"""
import argparse
import base64


def b32_decode(text):
    s = "".join(text.split()).upper()
    s += "=" * ((8 - len(s) % 8) % 8)
    return base64.b32decode(s)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--file", help="текст с 5 строками Base32")
    args = ap.parse_args()
    if args.file:
        text = open(args.file, encoding="utf-8").read()
    else:
        text = (
            "GCBAGHBQQGKQMCJKQZEIN5YNAECQ2MEB"
            "Q4YGMBQJFKDERBXXBUAQKDBQLECEMCIN"
            "ADTSEBJSRBXXEGJ45USOUBXNOTLJ2UEK"
            "UDGQU3Z5ZBX5NL2QDGOT2OUON6EH7CJT"
            "zftulojq72jsmsx4bftbjwlff4sgyawh"
        )
    raw = b32_decode(text)
    hexs = raw.hex()
    print("base32_chars:", len("".join(text.split())))
    print("bytes:", len(raw))
    print("hex:", hexs)
    print("starts_pbes2:", raw[4:7] == b"\x30\x81\x95" and bytes.fromhex("2a864886f70d01050d") in raw)
    print("has_pbkdf2_oid:", bytes.fromhex("2a864886f70d01050c") in raw)
    # Разбор по смещениям из ASN.1
    print("SEQUENCE tag/len:", raw[0:4].hex(), "-> total len:", int.from_bytes(raw[2:4], "big") + 4)
    salt_off = raw.find(b"\x04\x46")
    if salt_off >= 0:
        print("salt OCTET STRING at offset", salt_off, "declared 70 bytes, visible:", len(raw) - (salt_off + 2))
        print("visible salt hex:", raw[salt_off + 2:].hex())
    print("missing bytes to full object:", 800 - len(raw))
    print("can recover RSA n/p/q without remaining ciphertext+password: NO")


if __name__ == "__main__":
    main()

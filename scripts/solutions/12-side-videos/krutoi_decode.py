#!/usr/bin/env python3
"""Видео 12 (боковые ветки): расшифровка ролика Krutoi2006 OtMGZtZX22w.

1) Четыре жёлтых Base64-фрагмента склеиваются в ID `LXYMa45krME`.
2) Описание ролика — десятичные коды через пробел; после decimal->ASCII и
   шифра Виженера с ключом `LXYMAKRME` получается латинская фраза
   `EXSPECTATE CONTINUATIONEM A KRIPER2004. HOC MENSE ERIT`.
Запуск:
    python3 krutoi_decode.py
"""
FRAGMENTS = ["TFhZ", "TWE0", "NWty", "TUU="]
DECIMAL_DESC = "PUQBEMKMXP ZMZTSEGEEFMZEW R WVTMCD2004. HYT YIYPC QRSK"
VIGENERE_KEY = "LXYMAKRME"


def vigenere_decrypt(text, key):
    out = []
    j = 0
    for ch in text:
        if ch.isalpha():
            base = ord("A") if ch.isupper() else ord("a")
            shift = ord(key[j % len(key)].upper()) - ord("A")
            out.append(chr((ord(ch) - base - shift) % 26 + base))
            j += 1
        else:
            out.append(ch)
    return "".join(out)


def main():
    import base64
    joined = "".join(FRAGMENTS)
    print("fragments:", joined)
    print("base64 decode:", base64.b64decode(joined).decode())
    plain = vigenere_decrypt(DECIMAL_DESC, VIGENERE_KEY)
    print("vigenere:", plain)
    # Проверка: это не RSA-ключ и не новый ID; единственный ID — LXYMa45krME.
    return plain


if __name__ == "__main__":
    main()

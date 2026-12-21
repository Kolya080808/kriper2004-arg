#!/usr/bin/env python3
"""Видео 13 (сайты): Виженер для POST-ответа компьютераhelp24.ru и 12PSJ+3.

На `komputerhelp24.ru` после ответа `find a key VmlnZW7DqHJlIGNpcGhlcg==`
(Vigenère cipher) и комментария `<!-- doronin -->` форма `POST p=cicada204`
возвращает `qsn ggith`. Виженер с ключом `doronin` даёт `new stage`.
Скрипт также показывает, что `12PSJ+3` не является Base64-текстом/Plus Code.

Запуск:
    python3 solve_site.py
"""
import base64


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
    hint = base64.b64decode("VmlnZW7DqHJlIGNpcGhlcg==").decode()
    print("hint:", hint)
    response = "qsn ggith"
    print("response:", response)
    print("key doronin ->", vigenere_decrypt(response, "doronin"))
    raw = base64.b64decode("12PSJ+3=")
    print("12PSJ+3 base64 hex:", raw.hex(), "text:", raw.decode("utf-8", "replace"))


if __name__ == "__main__":
    main()

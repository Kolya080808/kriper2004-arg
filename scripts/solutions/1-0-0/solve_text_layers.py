#!/usr/bin/env python3
"""Видео 1 «0 0»: текстовые слои — Полибий, двоичный дом и часы.

Три независимых шага, которые дают подсказки к 11 загадкам:
  * polybius — строка 2:00–2:05, квадрат 6×6 для русского алфавита с «ё»;
  * house    — сетка 22×64 двоичных клеток (1:11–1:16), 1408 бит = 176 байт UTF-8;
  * clock    — 6-битные группы с часов (0:42–0:47), удаление одного дублирующего
               бита (слева в первом слове, справа во втором) и чтение по 5 битам.

Примеры:
    python3 solve_text_layers.py polybius
    python3 solve_text_layers.py clock
    python3 solve_text_layers.py house --bits-file house_bits.txt
"""
import argparse
import re

POLYBIUS_STRING = "31245256351636131163511141425623111411152624"
ALPHABET_6 = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"
ALPHABET_5 = "абвгдежзийклмнопрстуфхцчшщъыьэюя"

CLOCK_WORD1 = ("010000 011101 000010 000101 100000 100010 001000 "
               "110000 110011 001001")
CLOCK_WORD2 = "100000 001011 000111 010000 100001 100010 100000"
CLOCK_TAIL = ("00001", "00000")


def polybius(s=POLYBIUS_STRING):
    out = []
    for i in range(0, len(s), 2):
        row = int(s[i]) - 1
        col = int(s[i + 1]) - 1
        out.append(ALPHABET_6[row * 6 + col])
    return "".join(out)


def drop_digit(group, from_left):
    indices = range(len(group) - 1) if from_left else range(len(group) - 2, -1, -1)
    for i in indices:
        if group[i] == group[i + 1]:
            return group[:i] + group[i + 1:]
    return group


def clock(word1=CLOCK_WORD1, word2=CLOCK_WORD2, tail=CLOCK_TAIL):
    g1 = word1.split()
    g2 = word2.split()
    letters = [ALPHABET_5[int(drop_digit(g, True), 2)] for g in g1]
    letters += [ALPHABET_5[int(drop_digit(g, False), 2)] for g in g2]
    t1, t2 = (int(x, 2) for x in tail)
    return f"{''.join(letters[:len(g1)])} {''.join(letters[len(g1):])} {t1} {t2}"


def house(bits):
    bits = re.sub(r"[^01]", "", bits)
    usable = len(bits) - len(bits) % 8
    return bits[:usable], bytes(int(bits[i:i + 8], 2) for i in range(0, usable, 8)).decode("utf-8", "replace")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("polybius")
    p.add_argument("--string", default=POLYBIUS_STRING)
    sub.add_parser("clock")
    h = sub.add_parser("house")
    h.add_argument("--bits-file", required=True, help="файл с 0/1 из сетки 22×64")
    args = ap.parse_args()
    if args.cmd == "polybius":
        print(polybius(args.string))
    elif args.cmd == "clock":
        print(clock())
    elif args.cmd == "house":
        bits = open(args.bits_file, encoding="utf-8").read()
        clean, text = house(bits)
        print(f"bits={len(clean)} bytes={len(clean)//8}")
        print(text)


if __name__ == "__main__":
    main()

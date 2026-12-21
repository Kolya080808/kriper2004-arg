#!/usr/bin/env python3
"""Видео 5 «ointofnoretur» (EB-1yVMK5l8): восстановление ID из строки.

На синем экране строка `EpqVLMZRup2VRE` (14 символов). Название ролика —
`pointofnoreturn` без первой и последней букв. Рабочее правило: удалить
каждый 4-й символ справа (4-й, 8-й, 12-й), то есть `q`, `Z`, `2`:
    Ep[q]VLM[Z]Rup[2]VRE -> EpVLMRupVRE
Запуск: python3 solve_id.py
"""
import argparse
import itertools

RAW = "EpqVLMZRup2VRE"
TARGET = "EpVLMRupVRE"


def delete_every_4th_right(s):
    return "".join(ch for i, ch in enumerate(s) if (len(s) - i) % 4 != 0)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--all", action="store_true", help="показать все 364 удаления 3 символов")
    args = ap.parse_args()
    got = delete_every_4th_right(RAW)
    print(f"{RAW} -> {got}")
    print("url: https://youtu.be/" + got)
    if args.all:
        seen = set()
        for positions in itertools.combinations(range(len(RAW)), 3):
            cand = "".join(ch for i, ch in enumerate(RAW) if i not in positions)
            if cand not in seen:
                seen.add(cand)
        print("unique candidates with 3 deletions:", len(seen))
        for cand in sorted(seen):
            if cand == TARGET:
                print("match:", cand)


if __name__ == "__main__":
    main()

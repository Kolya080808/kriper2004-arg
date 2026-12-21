#!/usr/bin/env python3
"""Видео 11 (fan-recap Walterino Lgnzo6_wCFQ): декод коротких Base64-фраз.

Скрипт проверяет, что новые сообщения старого стрима RXC3l0hbegs — обычные
UTF-8 фразы, а не ключи/ссылки. Запуск:
    python3 decode_phrases.py
"""
import base64

PHRASES = [
    "0JTQvtGB0YLQsNCy0LvQtdC90L4g0L3QsCDRgdGC0LDQvdGG0LjRjjog0KHRg9C/0LXRgCDRgdGD0L8g0LjQtyDQv9GA0L7RhtC10YHRgdC+0YDQvtCy",
    "0JTQvtGB0YLQsNCy0LvQtdC90L4g0L3QsCDRgdGC0LDQvdGG0LjRjjog0JLQvtC70YjQtdCx0L3Ri9C5INGB0YPQvyDQuNC3INC+0LrRg9GA0LrQvtCy",
    "0KLRgNC10LHRg9C10YLRgdGPINGA0LDQt9Cy0LvQtdGH0LXQvdC40LUu",
    "0J/QvtGH0YLQvtCy0YvQuSDRj9GJ0LjQuiDQv9GD0YHRgi4=",
    "0J/QvtC/0YDQvtCx0YPQudGC0LUg0L7RgtC+0YDQstCw0YLRjNGB0Y8g0L3QsCDRgNC10LrQu9Cw0LzRgy4g0KDQsNGB0L/QvtC70L7QttC10L3QuNC1INC80LXRgdGC0LAg0YHQtdGA0LLQtdGA0LA6INCa0LjRgNCwLg==",
    "0K8g0L/RgNC40L3QuNC80LDRjiDQt9Cw0Y/QstC60Lgg0L3QsCDQv9C10YHQvdC4LCDQvdCwINC00LDQvdC90YvQuSDQvNC+0LzQtdC90YIsINC60L7RgtC+0YDQsNGPINC30LTQtdGB0Ywg0LfQstGD0YfQuNGCLCDQstGL0LTQtdGA0LbQsNC90LAg0LjQvNC10L3QvdC+INCyINGN0YLQvtC8INGB0YLQuNC70LUu",
    "MjA0",
    "QWxwaGEg",
]


def main():
    for s in PHRASES:
        data = base64.b64decode(s, validate=True)
        print(f"{s[:28]:28s} -> {data.decode('utf-8', 'replace')!r}")


if __name__ == "__main__":
    main()

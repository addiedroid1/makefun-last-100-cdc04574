#!/usr/bin/env python3
"""Write the entry line to /output/entry.txt.

One line, 169 characters: dinner for mum, thirty years in the making.
"""

import os

LINE = (
    "I would spend my last $100 on dinner for my mum "
    "at the good restaurant, the one she always walks past, "
    "because she has fed me for thirty years and never once "
    "let me pay."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

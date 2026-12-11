#!/usr/bin/env python3
"""Write the brutally honest restart popup line to /output/entry.txt."""

import os

LINE = (
    "Restart Required to Install Updates. Your 40 unsaved tabs will not "
    "survive. Neither will your train of thought. Restart now, or in "
    "15 minutes when we do it for you."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()

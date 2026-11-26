#!/usr/bin/env python3
"""Write this entry's one-line clause to /output/entry.txt."""

import os, sys

ENTRY = "By accepting these terms, you agree that your shadow remains the property of the Company and may be rented out on overcast days."
MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def main():
    if len(ENTRY) > MAX_CHARS:
        print("error: entry exceeds the 200-character cap", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as out:
        out.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

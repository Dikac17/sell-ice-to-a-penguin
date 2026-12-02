#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line (make.fun) — one-line ice pitch.

Writes a single line of at most 199 characters to /output/entry.txt.
Standard library only.
"""

import os
import sys

ENTRY_TEXT = (
    "Why settle for the ice you were born on when you could own the ice "
    "every penguin wants? Limited batch, hand-numbered, and it melts slower "
    "than your neighbour's excuses."
)

MAX_CHARS = 199


def main() -> int:
    text = ENTRY_TEXT.strip()
    if not text:
        print("entry text is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"entry is {len(text)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    # Read back and confirm the file holds exactly what was intended.
    with open("/output/entry.txt", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("verification failed: file content differs", file=sys.stderr)
        return 1
    print(f"wrote /output/entry.txt ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

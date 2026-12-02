#!/usr/bin/env python3
"""Worst excuse for replying k to a three-paragraph message.

Writes the chosen one-line excuse to /output/entry.txt and prints it.
Stdlib only. Deterministic: the same line on every run.
"""

import os
import sys

LINE = "I wrote you a four-paragraph reply, but my phone overheated, deleted three of them, and left the k behind as a souvenir."

OUT_DIR = os.environ.get("ENTRY_OUTPUT_DIR", "/output")


def main() -> int:
    if len(LINE) > 280 or len(LINE) < 1 or "\n" in LINE or not LINE.strip():
        sys.stderr.write("entry fails the gate: one line, 1-280 chars\n")
        return 1
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

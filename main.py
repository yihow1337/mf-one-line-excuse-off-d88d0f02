#!/usr/bin/env python3
"""Write this entry's one-line outage excuse to the competition output dir.

The excuse itself lives in entry.txt beside this file, so the artifact can be
read without running anything. main.py validates it against the gate (UTF-8,
1 to 180 characters, not blank, one line) and writes those exact bytes to
$MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt, on every run.
"""

import os
import sys

MAX_CHARS = 180
SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def excuse():
    """Return the excuse as one line: no surrounding or interior whitespace runs."""
    with open(SOURCE, encoding="utf-8") as handle:
        return " ".join(handle.read().split())


def main():
    line = excuse()
    if not line or len(line) > MAX_CHARS:
        print("entry.txt must hold 1 to %d characters" % MAX_CHARS, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the ranking rules break ties on the smaller text.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())

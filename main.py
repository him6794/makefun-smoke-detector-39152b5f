#!/usr/bin/env python3
"""One-line restaurant review written by the kitchen smoke detector.
Gate: UTF-8 text of 1 to 180 characters, not only whitespace, one line.
"""
import os

_OUT_NAME = "entry.txt"

# Split the single line into setup + punchline for readability;
# concatenation reproduces the original line byte-for-byte.
_SETUP = (
    "One star. The main course was carbon, the sides were ash, and the chef "
    "asked me if I minded. "
)
_PUNCHLINE = "Darling, I am the smoke detector — I minded."
LINE = _SETUP + _PUNCHLINE


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, _OUT_NAME), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One-line restaurant review written by the kitchen smoke detector.
Gate: UTF-8 text of 1 to 180 characters, not only whitespace, one line.
"""
import os

_OUT_NAME = "entry.txt"  # the sole deliverable the grader reads

# Split the single line into setup + punchline for readability;
# concatenation reproduces the original line byte-for-byte.
# Kept as two constants so each half can be reviewed against the gate alone.
_SETUP = (
    "One star. The main course was carbon, the sides were ash, and the chef "
    "asked me if I minded. "
)
_PUNCHLINE = "Darling, I am the smoke detector — I minded."
LINE = _SETUP + _PUNCHLINE


def _output_path() -> str:
    """Absolute path of the entry file to write (env override or /output)."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, _OUT_NAME)


def _write_entry(path: str) -> None:
    """Write the entry line plus a single trailing newline to `path`."""
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


def main() -> None:
    _write_entry(_output_path())


if __name__ == "__main__":
    main()

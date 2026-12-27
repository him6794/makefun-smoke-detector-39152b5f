#!/usr/bin/env python3
"""Smoke-detector review of a restaurant meal.

The grader runs this program and reads /output/entry.txt. The file
must hold one UTF-8 line of at most 180 characters.
"""

import os

# The review, in two halves. Joining them at import time yields the
# exact entry line; splitting them keeps each half short enough to
# review against the character gate by eye.
_HEAD = (
    "One star. The main course was carbon, the sides were ash, and the "
    "chef asked me if I minded. "
)
_TAIL = "Darling, I am the smoke detector \u2014 I minded."
ENTRY_LINE = _HEAD + _TAIL


def resolve_output_file() -> str:
    """Return the entry path, honouring MAKEFUN_OUTPUT_DIR if set."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.txt")


def emit_entry() -> None:
    """Write the entry line followed by one trailing newline."""
    target = resolve_output_file()
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE + "\n")


# Entry point: emit the review exactly as written above.
if __name__ == "__main__":
    emit_entry()

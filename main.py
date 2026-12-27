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


def _line_problem(text: str, limit: int) -> str | None:
    """Describe why text fails the gate, or None when it passes cleanly."""
    if "\n" in text:
        return "contains a line break"
    if not text.strip():
        return "is only whitespace"
    if len(text) > limit:
        return f"is {len(text)} characters, over the {limit} limit"
    return None


# Diagnostics for local debugging only; the emitted file is unaffected.
def _gate_report(text: str, limit: int) -> dict[str, object]:
    """Summarise how text stands against the one-line gate, for humans."""
    return {
        "characters": len(text),
        "limit": limit,
        "single_line": "\n" not in text,
        "non_blank": bool(text.strip()),
        "within_limit": len(text) <= limit,
        "problem": _line_problem(text, limit),
    }


def _validate_entry_line() -> None:
    """Fail fast if the joined review would break the 180-char one-line gate."""
    problem = _gate_report(ENTRY_LINE, 180)["problem"]
    if problem is not None:
        raise ValueError(f"review must be one non-blank line of at most 180 characters: {problem}")


def emit_entry() -> None:
    """Write the entry line followed by one trailing newline."""
    _validate_entry_line()
    target = resolve_output_file()
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE + "\n")


# Entry point: emit the review exactly as written above.
if __name__ == "__main__":
    emit_entry()

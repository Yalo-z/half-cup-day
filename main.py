#!/usr/bin/env python3
"""A tiny invented holiday for today.

Half-Cup Day turns the first drink of the day into a small
ceremony: half a cup by a window, phone face-down, doing
absolutely nothing. The name is easy to remember and anyone
can celebrate it today with what they already have.
"""

import os
from pathlib import Path

HOLIDAY = (
    "Half-Cup Day: drink the first half of your coffee by a "
    "window, phone face-down, doing absolutely nothing."
)
MAX_CHARS = 140


def validate(text):
    """Reject anything over the limit or not a single clean line."""
    problems = []
    if not text.strip():
        problems.append("empty")
    if len(text) > MAX_CHARS:
        problems.append("too long")
    if any(ch in text for ch in "\n\r\t"):
        problems.append("not one line")
    if "  " in text:
        problems.append("double space")
    if text != text.strip():
        problems.append("padded")
    if ":" not in text:
        problems.append("no holiday name")
    elif len(text.split(":", 1)[0]) > 30:
        problems.append("holiday name too long")
    if problems:
        raise ValueError("invalid entry: " + ", ".join(problems))
    return text


def destination():
    """Where the harness expects the entry file to land."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main():
    line = validate(HOLIDAY)
    destination().write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()

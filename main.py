#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes a single text message from a thirsty houseplant to its owner,
after a week without water, to /output/entry.txt.

The line is a fixed, hand-written string: no randomness, no network,
no input files, so every run produces byte-identical output.
"""

import os

ENTRY = "Seven days dry, twelve leaves down, and you still haven't noticed \u2014 the fern and I are unionizing."

OUTPUT_PATH = "/output/entry.txt"

# Competition caps (from the kit's gate): 1 line, at most 20 words,
# 1-140 UTF-8 characters, no stage directions.
MAX_WORDS = 20
MAX_CHARS = 140


def build_entry() -> str:
    """Return the complaint line, exactly as it appears on the owner's phone."""
    return ENTRY


def check_entry(text: str) -> None:
    """Enforce the competition caps before anything is written."""
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    words = text.split()
    assert 1 <= len(words) <= MAX_WORDS, "entry must be at most 20 words"
    assert 1 <= len(text.encode("utf-8")) <= MAX_CHARS, "entry must be 1-140 chars"


def main() -> None:
    text = build_entry()
    check_entry(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

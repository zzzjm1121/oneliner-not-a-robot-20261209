#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — one-liner entry for make.fun.

The entry program writes the entry text to the grader's output file.
Gate: 250 characters of UTF-8 text, one sentence, 25 words at most, written 2026-12-09.
Proof by toaster: only a human loses an argument to kitchen appliances.
"""

import os

MAX_CHARS = 250
MAX_WORDS = 25

PARTS = (
    "I argued with my toaster for twenty minutes about whose turn it was to make "
    "breakfast, and lost, because it had already eaten my bread."
)


def entry_text() -> str:
    """Join the parts and check the gate."""
    text = "".join(PARTS)
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry text outside the gate")
    if len(text.split()) > MAX_WORDS:
        raise ValueError("entry text over the word limit")
    if not text.strip():
        raise ValueError("entry text is blank")
    return text


# Entry point: write entry.txt and exit.
def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(entry_text() + "\n")


if __name__ == "__main__":
    main()

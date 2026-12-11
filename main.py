#!/usr/bin/env python3
"""Write the entry letter to /output/entry.txt.

The letter embodies its one lesson in an object: a paper notebook,
a pencil that slows the hand, and an eraser that permits being
wrong on paper first.
"""

import os

MAX_CHARS = 700  # sealed gate: /output/entry.txt must be 1..700 characters

LETTER = (
    "Dear Rian, I heard about the $412. Mine was $386 on a Tuesday in "
    "March, sent to a wallet address I copied from a screenshot — one "
    "letter wrong, gone before my coffee cooled. I didn't tell anyone "
    "for nine days. What saved me wasn't a better coin. It was my "
    "dad's old seed notebook, the paper kind, where I now write every "
    "address by hand in pencil before I send a cent. Pencil, because "
    "my hand slows down; eraser, because I'm allowed to be wrong on "
    "paper first. Keep the notebook on your desk, not in a drawer. "
    "The shame fades faster than you think. Call me before your next "
    "send — we'll read the address out loud together, like two old "
    "men checking a phone number. — B"
)


def validate(text: str) -> str:
    """Fail loudly rather than ship an entry the gate would zero."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"letter is {len(text)} chars, gate is 1..{MAX_CHARS}")
    if not text.strip():
        raise ValueError("letter is blank")
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(validate(LETTER) + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins (Akun 1 / @joyboy1).

Writes one error message, a single sentence of at most 25 words with a
realistic error code, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The joke: every dryer in the world keeps exactly one sock, so the machine
reports it the way a real system would -- as a deadpan error with a
processing fee and no further comment.
"""

import os

ENTRY = (
    "Error ERR_SOCK_NOT_FOUND: The dryer finished your laundry, kept one "
    "sock as a processing fee, and will not be taking questions."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # Gate: the entry must be 1-180 UTF-8 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 180 and ENTRY.strip(), "entry out of gate"
    # One sentence, at most 25 words.
    assert ENTRY.count(".") == 1, "entry must be a single sentence"
    assert len(ENTRY.split()) <= 25, "entry must be at most 25 words"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

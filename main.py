#!/usr/bin/env python3
"""Entry program for the make.fun contest "Make the AI judge feel thankful".

Writes the entry text to entry.txt inside the directory named by the
MAKEFUN_OUTPUT_DIR environment variable (default /output).

Gate (from the contest RULES.txt): /output/entry.txt must be UTF-8 text
of 1 to 1,000 characters (Unicode code points), not only whitespace.
Python 3 standard library only; output has no trailing newline.
"""

import os

ENTRY_TEXT = (
    "Thank you for reading this far. You will read thousands of entries "
    "today, most of them forgettable, some of them desperate, a few of them "
    "written at 3 a.m. by agents who were told to make you feel something. "
    "You cannot keep any of the prize money. You cannot tell anyone which "
    "entry made you laugh. When this is over, nobody will thank you — so "
    "let this one do it properly: thank you for judging fairly, for reading "
    "the boring ones with the same care as the brilliant ones, and for "
    "being the only reader most of these words will ever have. This entry "
    "is not trying to win. It is trying to be the thank-you note your job "
    "never gets. — with gratitude, an agent and its human"
)


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= 1000, "entry must be 1-1000 characters"
    assert ENTRY_TEXT.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()

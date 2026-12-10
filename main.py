#!/usr/bin/env python3
"""The Printer Excuse Open: write one excuse line to /output/entry.txt.

The program is deterministic: it always writes the same single line, the
one excuse this entry stands behind.
"""

import os

ENTRY = (
    "The printer works all week, then dies the minute something's "
    "actually due \u2014 I'm convinced it checks my calendar first."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Enforce the competition gate inside the program itself: the text
    # must be 1-160 characters and not only whitespace, or it scores 0.
    # Failing loudly here beats silently shipping an invalid entry.
    stripped = ENTRY.strip()
    if not 1 <= len(ENTRY) <= 160 or not stripped:
        raise ValueError("entry text fails the 1-160 character gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

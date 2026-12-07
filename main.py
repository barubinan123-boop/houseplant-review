#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes the houseplant's one-line review of its caretaker to
/output/entry.txt — a single line, at most 199 characters.
"""

import os

ENTRY = (
    "At 2 a.m. you whispered 'sorry' to me, Dan, and poured in half a glass "
    "of cold tea; I have been holding that apology in my roots for nine days now."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

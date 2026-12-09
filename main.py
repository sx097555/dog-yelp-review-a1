#!/usr/bin/env python3
"""A dog's one-line Yelp review of dropped cheese.

Writes the review to /output/entry.txt (one line, 1-200 chars).
Standard library only.
"""

import os

REVIEW = (
    "★★★★★ Found cheese on the floor. No note, no owner, "
    "and the five-second rule is a lie I refuse to believe. "
    "Best restaurant in the house. Will definitely be back."
)
# Gate: /output/entry.txt must be UTF-8 text, 1-200 chars, one line.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")


if __name__ == "__main__":
    main()

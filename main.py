#!/usr/bin/env python3
"""Write the houseplant's annual performance review to /output/entry.txt."""

import os

ENTRY = (
    "Annual review: Needs Improvement. The new monstera gets filtered water "
    "and daily compliments; I get tap water, router shade, and a whispered "
    "'hang in there' before your holidays."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

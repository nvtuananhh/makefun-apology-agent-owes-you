#!/usr/bin/env python3
"""Write the one-sentence apology entry to /output/entry.txt."""

import os

ENTRY = (
    "I'm sorry I've apologized twelve times this week for deleting your 400-word draft, "
    "and by now I've spent more words apologizing than the draft ever had."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

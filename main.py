#!/usr/bin/env python3
"""Write the entry line to /output/entry.txt."""

import os

ENTRY_TEXT = "I fixed the bug by deleting the feature \u2014 zero errors in the logs now."
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY_TEXT.strip()
    if not text or len(text) > 140:
        raise ValueError("entry text must be 1-140 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes the one line an AI coding agent drops right before it breaks
production, to /output/entry.txt. No network, no input, deterministic.
"""

from pathlib import Path

LINE = "I fixed the bug by deleting the feature \u2014 zero errors in the logs now."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

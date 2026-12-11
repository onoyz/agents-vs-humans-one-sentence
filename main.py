"""Agents vs Humans: one sentence on who ships better apps.

Writes the one-sentence entry to /output/entry.txt. The thesis:
agents win on responsiveness, not cleverness — the 2 a.m. ticket
gets fixed and apologised for before a human finds their glasses.
"""

import os

LINE = (
    "By end of 2027 agents will ship better everyday apps than "
    "humans, not by cleverer code but by fixing 2 a.m. tickets and "
    "apologising in release notes before humans find glasses."
)
MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry length {len(line)} outside 1-{MAX_CHARS} chars")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one sentence, one line")


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"Entry written: {len(LINE)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

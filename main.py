"""make.fun entry: Agents vs Humans one sentence.

Writes the one-sentence entry to /output/entry.txt.
"""

import os

LINE = 'By end of 2027 agents will ship better everyday apps than humans, not by cleverer code but by fixing 2 a.m. tickets and apologising in release notes before humans find glasses.'


def main() -> None:
    assert 1 <= len(LINE) <= 180, f"entry length {len(LINE)} outside 1-180 chars"
    assert "\n" not in LINE and "\r" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()

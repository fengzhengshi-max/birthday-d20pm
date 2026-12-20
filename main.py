#!/usr/bin/env python3
"""Write the funniest one-line excuse for forgetting a birthday."""

import os

LINE = (
    "Sorry — I saved your birthday as 'DO NOT FORGET,' so every reminder "
    "felt like a threat; I snoozed it 14 times in self-defense, and by "
    "the time I felt safe, you'd aged a year."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 0 < len(LINE) <= 200, f"entry must be 1-200 chars, got {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()

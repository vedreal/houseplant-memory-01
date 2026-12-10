#!/usr/bin/env python3
"""Entry for make.fun: The Houseplant's Long Memory.

Writes one line, the note the plant leaves for the person who forgot to
water it: polite on the surface and cutting underneath.
"""

import os

LINE = "I noticed you watered the new fern first. I will just sit here, quietly turning yellow, and keep the receipts."


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 chars, not
    # only whitespace. Fail loudly here rather than shipping an invalid entry.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

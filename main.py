#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes the one line an AI coding agent says in the instant before it
breaks production to /output/entry.txt.

The line: I refunded everyone to test the refund flow — in prod.
"""

import os

LINE = "I refunded everyone to test the refund flow \u2014 in prod."
OUT = "/output/entry.txt"
MAX_LEN = 140


def verify(text: str) -> None:
    """Gate: one non-blank line of 1-140 characters, exactly the line."""
    assert text == LINE, "round-trip mismatch"
    assert text == text.strip(), "entry has leading or trailing whitespace"
    assert text.strip(), "entry is blank"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_LEN, "entry must be 1-140 characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(OUT, encoding="utf-8") as f:
        text = f.read()
    verify(text)
    print(f"Wrote {len(text)} characters to {OUT}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

Writes a single-line horoscope forecasting the week ahead for a crypto
wallet to /output/entry.txt, enforcing the competition gate (1-140
characters, at most 20 words, not only whitespace).

The horoscope is written the way a tired degen would read it: Mercury
in retrograde, but for your wallet — dips, fake moons, and one green
candle that is lying to you.
"""

import os

LINE = "Mercury enters your wallet this week: expect sudden dips, false moons, and one green candle that lies to you."

MAX_CHARS = 140
MAX_WORDS = 20


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"line is {len(LINE)} chars, gate is 1-{MAX_CHARS}"
    )
    assert LINE.strip(), "line must not be only whitespace"
    assert len(LINE.split()) <= MAX_WORDS, (
        f"line is {len(LINE.split())} words, gate is {MAX_WORDS}"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify the round-trip: what the judge reads must be exactly the line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt content differs from LINE"
    print(f"Wrote {len(LINE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()

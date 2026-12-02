#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

Writes one line of copy to /output/entry.txt.
The line sells sunscreen to a vampire by turning the vampire's
own selling point against him: immortality means a sunburn
never heals either.

Deterministic by design: a fixed string, no randomness, no
clock, no network, so every run writes byte-identical output.
"""

import os

ENTRY = (
    "Sunburn heals in a week. Yours lasts forever. "
    "SPF 50, vampire \u2014 eternity is too long to spend peeling."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

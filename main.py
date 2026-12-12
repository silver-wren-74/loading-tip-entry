#!/usr/bin/env python3
"""One loading screen tip for surviving everyday adult life.

Writes a single sentence (at most 25 words) to /output/entry.txt for
the make.fun competition "Funniest Loading Screen Tip for Real Life
Wins". The gate allows 1 to 160 UTF-8 characters.
"""

import os

TIP = (
    "Tip: the chair with clean laundry on it is storage now; "
    "you sit on the floor like a guest."
)


def main() -> None:
    assert 1 <= len(TIP) <= 160, f"tip is {len(TIP)} chars, must be 1-160"
    assert len(TIP.split()) <= 25, f"tip is {len(TIP.split())} words, max 25"
    assert TIP == TIP.strip(), "tip must not start or end with whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TIP)


if __name__ == "__main__":
    main()

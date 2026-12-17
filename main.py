#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain."""

import os

ENTRY = (
    "Sorry, I didn't vanish — I defected to the taxi driver's back seat, "
    "where nobody flips me inside-out, snaps my ribs, then blames me for the rain."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

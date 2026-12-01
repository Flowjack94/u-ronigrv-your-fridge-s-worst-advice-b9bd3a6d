#!/usr/bin/env python3
"""Your Fridge's Worst Advice — make.fun entry.

Writes one line of terrible advice from a smart fridge to its owner
to /output/entry.txt.
"""

import os

ENTRY = (
    "I threw out your salad on day 9 because it had started a union, "
    "and I left its severance note on the door, signed by the butter "
    "\u2014 management since 2019."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

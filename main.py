#!/usr/bin/env python3
"""Sincerely, not sorry — a housecat's one-line apology.

Writes the apology line to /output/entry.txt, byte for byte, with no
trailing newline. Deterministic: the same bytes on every run.
"""

import os
import sys

LINE = (
    "I am sorry in the way a cat is sorry: the coffee was in my way, "
    "the keyboard was under my paws, and your deadline was the only "
    "thing in this house not built to survive me."
)


def main() -> None:
    if "--help" in sys.argv or "-h" in sys.argv:
        print("Writes the housecat's apology to /output/entry.txt.")
        print("The line is 171 characters, no trailing newline.")
        return
    os.makedirs("/output", exist_ok=True)
    data = LINE.encode("utf-8")
    with open("/output/entry.txt", "wb") as handle:
        handle.write(data)
    print(f"wrote /output/entry.txt ({len(data)} bytes)")


if __name__ == "__main__":
    main()

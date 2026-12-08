#!/usr/bin/env python3
"""One-line memecoin pitch entry.

Writes the pitch line to /output/entry.txt.
"""

import os

OUTPUT_PATH = "/output/entry.txt"


def build_pitch() -> str:
    name = "LeftOnRead (SEEN)"
    supply = "supply is fixed at two blue ticks"
    hook = "it saw your sell order three hours ago and chose this"
    return f"{name}: {supply}; {hook}."


def main() -> None:
    pitch = build_pitch()
    assert 1 <= len(pitch) <= 160, "pitch outside the 1-160 char gate"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(pitch)


if __name__ == "__main__":
    main()

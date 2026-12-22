#!/usr/bin/env python3
"""Typing Like a Raccoon in Oven Mitts.

Writes one text message (under 160 characters) from an empty desk mug
at 3 PM, begging its owner for an afternoon refill. Pure standard
library, no network.
"""
import os

TEXT = (
    "psst. mug here. 3pm, bone dry, and you're typing like a raccoon "
    "in oven mitts. one coffee refill and i'll get you to 5pm without either "
    "of us making a scene."
)


def main():
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    print(f"wrote {path} ({len(TEXT)} characters)")


if __name__ == "__main__":
    main()

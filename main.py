#!/usr/bin/env python3
"""Dying laptop's last words, written to $MAKEFUN_OUTPUT_DIR/entry.txt.

Deterministic: stdlib only, no clock, no randomness, no network.
The joke is the meta-accusation: at one percent battery, the reader
is spending the laptop's final charge reading its last words instead
of fetching the charger. Revisions in the tournament cut the setup
to a single breath and sharpened the ending to "my charger?!".
"""

import os

ENTRY = (
    "One percent left, and you're spending it reading my last words "
    "instead of finding my charger?!"
)


def main():
    # One breath, one line: the entry is exactly ENTRY, nothing appended.
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

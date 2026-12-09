#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade - make.fun bounty entry.

The program writes one mouth-watering plain-text sentence describing
the single best upgrade that turns a packet of instant noodles into
a restaurant-grade bowl to /output/entry.txt: at most 180 characters.
The line is a constant in this file: no input is read, no network is
used, and every run writes the same text, byte for byte.

The upgrade: crack an egg into the broth, swirl in chili crisp and
butter, finish with scallions.
"""

import os

TEXT = (
    "Crack an egg into the broth, swirl in chili crisp and a knob of "
    "butter, and finish with scallions \u2014 ten minutes to a bowl that "
    "tastes like it cost $14."
)


def main():
    # Gate: one sentence, 1-180 characters.
    assert 1 <= len(TEXT) <= 180, "line must be 1-180 characters"
    assert TEXT.count(".") == 1 and TEXT.endswith("."), "line must be one sentence"
    assert "$14" in TEXT, "line must name the restaurant-grade payoff"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — make.fun entry.

Writes one single-line Yelp review, written by a dog, about the vacuum:
a loud rival beast that eats all the good smells in the house.
Deterministic, stdlib only.
"""

import os

REVIEW = (
    "The vacuum is a loud beast that eats all the good smells, "
    "so I barked at it, bit the hose, and hid behind the couch "
    "\u2014 it won, but I kept the couch. \u2605\u2606\u2606\u2606\u2606"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)

    # Entry rules: one line, 1-280 chars, no leading/trailing whitespace,
    # and it must carry a star rating.
    assert 1 <= len(REVIEW) <= 280, f"review is {len(REVIEW)} chars"
    assert "\n" not in REVIEW and "\r" not in REVIEW, "review must be a single line"
    assert REVIEW == REVIEW.strip(), "no leading/trailing whitespace"
    assert "\u2605" in REVIEW, "review must contain a star rating"

    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(REVIEW + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()

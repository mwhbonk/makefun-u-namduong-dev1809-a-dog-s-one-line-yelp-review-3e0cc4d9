#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review -- make.fun entry.

Writes one dog-written Yelp review of the vacuum to /output/entry.txt.
Deterministic: the same bytes on every run, no network, no input.
"""

import os

REVIEW = "The vacuum roars in, eats my crumbs, never shares. One star \u2014 would bark at it again."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open - one forecast line for the 2027 crisis.

Writes a single line (at most 140 characters) forecasting how chaotic the
2027 economic crisis will be, to entry.txt in the output directory.

Usage:
    python3 main.py [--output DIR]

The output directory defaults to $MAKEFUN_OUTPUT_DIR, else ./output.
Python 3.13, standard library only.
"""

import argparse
import os
import sys

ENTRY = (
    "In 2027, eggs hit $14 a dozen, the food-bank line wraps twice around "
    "the block, and a father tells his kids, 'Dinner is whatever's left.'"
)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Write the 2027 chaos forecast to entry.txt."
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Output directory (default: $MAKEFUN_OUTPUT_DIR or ./output)",
    )
    args = parser.parse_args()

    out_dir = args.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())

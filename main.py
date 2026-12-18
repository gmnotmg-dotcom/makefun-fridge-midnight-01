#!/usr/bin/env python3
"""Entry for the make.fun bounty 'One Line: The Fridge at Midnight'.

Writes one funny one-sentence line about opening the fridge at
midnight to entry.txt in the output directory.
"""
import os

LINE = (
    "I opened the fridge at midnight for a glass of water and stayed "
    "for a performance review from the last slice of cake, which had "
    "been waiting all day to discuss my choices."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Resignation in the Laundry Basket — one-line alarm clock excuse."""
import os

# The clock did its job; the laundry basket was the owner's counteroffer.
TEXT = (
    "I did ring at seven — you hurled me into the laundry basket, "
    "and after nine snoozes, I took that as my resignation."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

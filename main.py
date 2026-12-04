#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

Writes one newspaper headline to /output/entry.txt.
Python 3.13, standard library only, no network, deterministic.
"""

import os

HEADLINE = (
    "CRYPTO, 17, DIES AFTER BRIEF ILLNESS; "
    "IN LIEU OF FLOWERS, THE FAMILY ASKS THAT YOU BUY THE DIP"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Validate the headline before writing: one line, 1-200 chars, not
    # only whitespace, pure ASCII so the UTF-8 gate cannot fail.
    if not HEADLINE or HEADLINE != HEADLINE.strip():
        raise ValueError("headline must be non-empty and unpadded")
    if "\n" in HEADLINE or "\r" in HEADLINE:
        raise ValueError("headline must be a single line")
    if not 1 <= len(HEADLINE) <= 200:
        raise ValueError("headline must be 1-200 characters")
    if not HEADLINE.isascii():
        raise ValueError("headline must be ASCII")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(HEADLINE + "\n")
    # Byte-level round-trip re-read: what landed on disk must be exactly
    # the headline plus one trailing newline, nothing else.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    expected = (HEADLINE + "\n").encode("utf-8")
    if written != expected:
        raise RuntimeError("round-trip check failed: entry.txt mismatch")


if __name__ == "__main__":
    main()

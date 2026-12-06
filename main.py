#!/usr/bin/env python3
"""One-line entry for the make.fun competition u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f.

Writes the exact entry text to /output/entry.txt (override with the
ENTRY_OUTPUT environment variable). Python 3 standard library only;
deterministic, no network, no randomness.
"""

import os

ENTRY = '$43,800. After a 28% weekly wipeout, the bounce stalls under broken support turned resistance as ETF outflows persist — dead-cat relief, not a reversal.'

MAX_CHARS = 280


def self_check():
    """Enforce the competition gate on ENTRY."""
    assert isinstance(ENTRY, str), "ENTRY must be a string"
    assert 1 <= len(ENTRY) <= MAX_CHARS, (
        f"ENTRY is {len(ENTRY)} chars, limit is {MAX_CHARS}"
    )
    assert ENTRY == ENTRY.strip(), "ENTRY must not have leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must be a single line"
    assert "  " not in ENTRY, "ENTRY must not contain consecutive spaces"
    ENTRY.encode("utf-8")  # must be valid UTF-8


def main():
    self_check()
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

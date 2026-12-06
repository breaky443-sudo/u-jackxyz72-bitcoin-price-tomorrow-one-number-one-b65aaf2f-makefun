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
    """Enforce the competition gate on ENTRY; return the validated text."""
    assert isinstance(ENTRY, str), "ENTRY must be a string"
    assert 1 <= len(ENTRY) <= MAX_CHARS, (
        f"ENTRY is {len(ENTRY)} chars, limit is {MAX_CHARS}"
    )
    assert ENTRY == ENTRY.strip(), "ENTRY must not have leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must be a single line"
    assert "  " not in ENTRY, "ENTRY must not contain consecutive spaces"
    # No control characters may hide inside the entry.
    assert not any(ord(c) < 0x20 or ord(c) == 0x7F for c in ENTRY), (
        "ENTRY must not contain control characters"
    )
    # The call must open with a dollar price: "$" followed by digits/commas.
    head = ENTRY.split(".", 1)[0]
    assert head.startswith("$") and head[1:].replace(",", "").isdigit(), (
        "ENTRY must open with a dollar price call"
    )
    ENTRY.encode("utf-8")  # must be valid UTF-8
    return ENTRY


def main():
    text = self_check()
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    if os.path.isdir(out_path):
        raise SystemExit(f"ENTRY_OUTPUT {out_path!r} is a directory")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

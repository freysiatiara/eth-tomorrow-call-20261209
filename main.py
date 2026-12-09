#!/usr/bin/env python3
"""Write the sharpest ETH price call for the next trading day."""

import os

ENTRY = (
    "ETH falls tomorrow and closes below $1,380, driven by continued "
    "spot Ethereum ETF outflows; this call is wrong if ETH trades at "
    "or above $1,468 at any point tomorrow."
)


def main() -> None:
    if not isinstance(ENTRY, str):
        raise TypeError("entry must be a string")
    if not ENTRY.strip() or not 1 <= len(ENTRY) <= 240:
        raise ValueError("entry must be 1-240 non-blank characters")
    if ENTRY != ENTRY.strip() or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single trimmed line")
    output = os.environ.get("ENTRY_OUTPUT")
    if not output:
        output_dir = os.environ.get("OUTPUT_DIR")
        output = os.path.join(output_dir, "entry.txt") if output_dir else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(output))
    os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(output, 0o644)
    with open(output, "r", encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            raise IOError("entry read-back mismatch")


if __name__ == "__main__":
    main()

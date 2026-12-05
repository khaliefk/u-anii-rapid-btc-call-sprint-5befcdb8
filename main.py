#!/usr/bin/env python3
"""Rapid BTC Call Sprint entry.

Writes one committed line (<=160 chars) calling Bitcoin's next move
to /output/entry.txt. Deterministic, stdlib only, no network.
"""

import os

CALL = "BTC loses $41,666 after a failed $42,000 retest in 48h toward $38,500 Jan-24 low: 79% stay long post-$3.6B flush, so weekend stops cascade; void above $45k."


def output_path() -> str:
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main() -> None:
    assert 1 <= len(CALL) <= 160, f"call is {len(CALL)} chars"
    assert CALL.strip(), "call must not be only whitespace"
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(CALL + "\n")


if __name__ == "__main__":
    main()

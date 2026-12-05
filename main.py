#!/usr/bin/env python3
"""Rapid BTC Call Sprint entry.

Writes one committed line (<=160 chars) calling Bitcoin's next move
to /output/entry.txt. Deterministic, stdlib only, no network.
"""

import os

CALL = (
    "BTC breaks $42,000 within 48 hours toward $38,500: $3.6B flushed yet "
    "79% of accounts stay long and ETFs sold $716M, so every bounce gets sold."
)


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

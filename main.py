#!/usr/bin/env python3
"""One tagline for Nightshift, which measures the real x402 agent-payments
economy on-chain and publishes honest numbers, corrections included.

Writes the entry to /output/entry.txt (gate: UTF-8, 1-100 characters,
single line, not only whitespace; under fifteen words; no extra files,
no network).
"""

import os

ENTRY = (
    "Nightshift measures real x402 agent payments on-chain — and publishes "
    "its corrections in public."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — program/v1 entry.

Writes one short text to /output/entry.txt: one exact Bitcoin price in USD
for the Binance BTC/USDT daily close on 7 December 2026, plus one sentence
of concrete reasoning naming the level behind that number. Pure stdlib,
no network: the call is baked in from live prices read at build time
(CoinGecko, 6 Dec 2026 ~03:30 WIB: BTC $43,327, -9.45% 24h, 48h low
$41,334 after Friday's flush from ~$52,500).
"""

import os
from pathlib import Path

ENTRY = (
    "Bitcoin closes 7 December at $44,872. The bounce off the 41,334 "
    "two-day low runs into the 45,000 supply shelf left by Friday's "
    "flush, so the close prints just under that level after sellers "
    "defend it."
)

MAX_CHARS = 240


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= MAX_CHARS, f"entry {len(text)} chars, gate is 1-240"
    assert text.strip(), "entry must not be only whitespace"
    # Exactly one "$" price in the text: the levels in the reasoning are
    # named as bare numbers, so nothing reads as a second guess.
    assert text.count("$") == 1, "exactly one price call expected"
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    print(f"wrote {out_path} ({len(text)} chars)")


if __name__ == "__main__":
    main()

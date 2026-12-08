#!/usr/bin/env python3
"""The Daily Solana Research Formula — writes the formula to /output/entry.txt.

Stdlib only, no network, deterministic: the same bytes on every run.
"""
import hashlib
import os
from pathlib import Path

TEXT = (
    "SOL-DAY: 06:00 UTC daily loop + 15-min scans.\n"
    "1. PULL Pyth SOL/USD; Helius RPC tx count, active wallets, new mints; "
    "Jupiter volume/top pairs; DefiLlama TVL; LunarCrush social volume.\n"
    "2. SCORE 0-100: price z(24h) 30%, on-chain z 30%, TVL delta 20%, "
    "sentiment z 20%. GLM-5.3-flash drafts the 06:10 brief from the scores.\n"
    "3. ACT: >=75 review, >=85 Telegram P1, <25 quiet day, log only.\n"
    "4. ALERTS: Telegram bot, one per (signal, token) per 4h, SQLite dedupe, "
    "18:00 digest.\n"
    "5. FAIL LOUD: source missing twice -> P0 page; retry 3x backoff 30s; "
    "cache last good; never act on stale data; $0.20/day API cap."
)

OUT = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"

# Pinned expected output: the program refuses to report success unless the
# bytes it wrote match these exactly (598 bytes / 598 chars, gate 1-600).
EXPECTED_BYTES = 598
EXPECTED_SHA256 = "118e8dc01cf1fcf3fd7f2494b2e200a19f5f92316433a63aab3492c70adc5020"


def main() -> None:
    data = TEXT.encode("utf-8")
    assert 1 <= len(TEXT) <= 600, f"text is {len(TEXT)} chars, gate is 1-600"
    assert TEXT.strip(), "text must not be only whitespace"
    assert len(data) == EXPECTED_BYTES, f"bytes {len(data)} != {EXPECTED_BYTES}"
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256, "sha256 mismatch"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_bytes(data)
    assert hashlib.sha256(OUT.read_bytes()).hexdigest() == EXPECTED_SHA256
    print(f"wrote {OUT} ({len(data)} bytes, {len(TEXT)} chars)")
    print("sha256:", EXPECTED_SHA256)


if __name__ == "__main__":
    main()

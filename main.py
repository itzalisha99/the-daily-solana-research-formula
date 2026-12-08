# SPDX-License-Identifier: MIT
"""The Daily Solana Research Formula.

Writes the formula as a single deterministic text to /output/entry.txt.
No network, no clock, no randomness: the same bytes on every run.
"""

import os

ENTRY = (
    "SOL DAILY RESEARCH FORMULA \u2014 run 07:00 UTC. "
    "1 PULL: CoinGecko price+24h vol, Helius RPC TPS/tx count, "
    "Solscan whale flows, Santiment social volume, Dune DEX volume. "
    "2 SCORE: price vs 7d/30d MA; vol vs 30d median; TPS vs 7d avg. "
    "3 TRIGGER: alert only if 2 of 3 fire (|move|>5%, vol>2x median, "
    "TPS \u00b120%) AND on-chain confirms. "
    "4 ALERT: Telegram bot, 1 msg/signal, 30-min cooldown, "
    "18:00 UTC digest. "
    "5 FAIL-SAFE: retry 3x backoff, cache last good data, skip+log gaps, "
    "page on 2 missed runs. "
    "EXAMPLE 8 Dec 2026: SOL $59.16, -3.5% 24h, -18.4% 7d, vol $4.2B "
    "\u2014 2 signals, watch only, no buy alert."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 600, f"entry length {len(text)} out of 1..600"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    verify_written(text)


def verify_written(expected: str) -> None:
    """Read the file back and confirm it holds exactly the intended text."""
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        actual = f.read()
    assert actual == expected, "entry.txt does not match the intended text"
    assert 1 <= len(actual) <= 600, "entry length out of 1..600 after write"


if __name__ == "__main__":
    main()

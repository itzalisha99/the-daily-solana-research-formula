"""Daily Solana research formula: writes the formula to /output/entry.txt.

Deterministic: fixed text, no dates generated at runtime, no randomness.
"""

import os

ENTRY = (
    "SOL DAILY RESEARCH, 07:00 UTC, cron+Python: "
    "1 PULL CoinGecko price+vol, Helius txns+new tokens, Birdeye DEX flows, "
    "Dune active wallets. "
    "2 SCORE (0-6): |24h move|>3%=2, vol>$4B=1, DEX inflow>$50M=2, "
    "wallets +10% 7d=1. "
    "3 TRIGGER: score>=4 AND 2 of move/vol/inflow firing. "
    "4 ALERT: Telegram desk channel once per trigger, dedup key, 6h cooldown; "
    "LLM writes 3-line brief. "
    "5 FAIL-SAFE: source down=retry 3x/60s then page loudly, cache last good, "
    "never silent; 1 run/day, <$0.10. "
    "EX Dec 8: SOL $59.16, -3.5% 24h, -18.4% 7d, vol $4.2B -> "
    "move 2 + vol 1 = score 3, no trigger, watch."
)


def verify_written(path):
    """Read the entry back and confirm it is exactly what was intended."""
    with open(path, "r", encoding="utf-8", newline="\n") as f:
        text = f.read()
    if text != ENTRY:
        raise SystemExit("entry mismatch: written text differs from ENTRY")
    if not 1 <= len(text) <= 600:
        raise SystemExit("entry length %d outside the 1-600 gate" % len(text))
    return len(text)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    verify_written(path)


if __name__ == "__main__":
    main()

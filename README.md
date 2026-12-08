# the-daily-solana-research-formula

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/itzalisha99/the-daily-solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/itzalisha99/the-daily-solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical AI workflow formula that automates daily Solana market research and alerting: named data sources, an ordered daily loop, a two-of-three signal trigger, deduped Telegram alerting, and a fail-safe that retries, caches, and pages on missed runs. Includes a real worked example from 8 Dec 2026 (SOL $59.16, -3.5% 24h, -18.4% 7d, 24h volume $4.2B).

## Run it

```sh
python3 main.py
```

Writes the formula to `/output/entry.txt` (590 characters, deterministic — identical bytes on every run).

## The formula

1. **PULL (07:00 UTC):** CoinGecko price + 24h volume, Helius RPC TPS/tx count, Solscan whale flows, Santiment social volume, Dune DEX volume.
2. **SCORE:** price vs 7d/30d moving averages; volume vs 30d median; TPS vs 7d average.
3. **TRIGGER:** alert only if 2 of 3 signals fire (|move| > 5%, volume > 2x median, TPS ±20%) AND on-chain data confirms.
4. **ALERT:** Telegram bot, one message per signal, 30-minute cooldown, 18:00 UTC digest.
5. **FAIL-SAFE:** retry 3x with backoff, cache last good data, skip and log gaps, page on 2 missed runs.

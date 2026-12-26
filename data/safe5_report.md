# SAFE forward test (safe5)

Updated 2026-12-26 22:24 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 140/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 335 · settled: 335 · **trades at +10s: 140** · no trade (moved out of the 55-85c band or unconfirmed): 195
- Win rate **85.0%** vs break-even 76.4% (price paid + fee)
- **P&L after fees +178.05** at $10 a trade · per settled signal +0.53 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (81 blocks, used for the verdict): +0.43 to +2.11 · simple (diagnostic): +0.44 to +2.10
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +172.84

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 192/335 | 192 | +337.09 | 8 |
| +10s (primary) | 140/335 | 140 | +178.05 | 9 |
| +20s | 103/335 | 103 | +1.04 | 11 |
| +30s | 91/335 | 91 | -15.77 | 14 |
- 3:00 left: 69 trades, win 80%, P&L +30.76
- 2:00 left: 71 trades, win 90%, P&L +147.29

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 5 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.054, below 0 on 46/140
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

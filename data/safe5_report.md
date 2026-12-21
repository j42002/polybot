# SAFE forward test (safe5)

Updated 2026-12-21 18:40 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 103/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 262 · settled: 262 · **trades at +10s: 103** · no trade (moved out of the 55-85c band or unconfirmed): 159
- Win rate **83.5%** vs break-even 76.2% (price paid + fee)
- **P&L after fees +114.14** at $10 a trade · per settled signal +0.44 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (62 blocks, used for the verdict): +0.12 to +2.10 · simple (diagnostic): +0.10 to +2.12
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +110.29

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 145/262 | 145 | +232.88 | 6 |
| +10s (primary) | 103/262 | 103 | +114.14 | 7 |
| +20s | 75/262 | 75 | -18.62 | 8 |
| +30s | 67/262 | 67 | -37.83 | 11 |
- 3:00 left: 49 trades, win 73%, P&L -12.71
- 2:00 left: 54 trades, win 93%, P&L +126.85

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.78s, max 1.43s
- Market lookup failed: 3 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.055, below 0 on 32/103
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

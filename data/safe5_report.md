# SAFE forward test (safe5)

Updated 2026-12-27 02:12 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 142/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 338 · settled: 338 · **trades at +10s: 142** · no trade (moved out of the 55-85c band or unconfirmed): 196
- Win rate **84.5%** vs break-even 76.4% (price paid + fee)
- **P&L after fees +171.24** at $10 a trade · per settled signal +0.51 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (82 blocks, used for the verdict): +0.37 to +2.04 · simple (diagnostic): +0.37 to +2.04
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +165.95

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 194/338 | 194 | +330.28 | 8 |
| +10s (primary) | 142/338 | 142 | +171.24 | 9 |
| +20s | 105/338 | 105 | -6.44 | 11 |
| +30s | 93/338 | 93 | -23.40 | 14 |
- 3:00 left: 70 trades, win 80%, P&L +34.20
- 2:00 left: 72 trades, win 89%, P&L +137.04

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 5 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.055, below 0 on 46/142
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

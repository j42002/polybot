# SAFE forward test (safe5)

Updated 2026-12-28 12:29 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 152/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 359 · settled: 359 · **trades at +10s: 152** · no trade (moved out of the 55-85c band or unconfirmed): 207
- Win rate **85.5%** vs break-even 76.2% (price paid + fee)
- **P&L after fees +207.81** at $10 a trade · per settled signal +0.58 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (87 blocks, used for the verdict): +0.58 to +2.16 · simple (diagnostic): +0.58 to +2.16
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +202.14

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 208/359 | 208 | +358.94 | 9 |
| +10s (primary) | 152/359 | 152 | +207.81 | 11 |
| +20s | 112/359 | 112 | +21.31 | 13 |
| +30s | 99/359 | 99 | -2.87 | 16 |
- 3:00 left: 73 trades, win 81%, P&L +43.57
- 2:00 left: 79 trades, win 90%, P&L +164.24

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 6 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.058, below 0 on 47/152
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

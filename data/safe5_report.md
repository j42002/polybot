# SAFE forward test (safe5)

Updated 2026-12-18 15:58 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 77/100 (no verdict) · research target 77/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 209 · settled: 209 · **trades at +10s: 77** · no trade (moved out of the 55-85c band or unconfirmed): 132
- Win rate **84.4%** vs break-even 76.2% (price paid + fee)
- **P&L after fees +94.71** at $10 a trade · per settled signal +0.45 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (47 blocks, used for the verdict): +0.06 to +2.40 · simple (diagnostic): +0.09 to +2.37
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +91.83

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 112/209 | 112 | +196.03 | 5 |
| +10s (primary) | 77/209 | 77 | +94.71 | 6 |
| +20s | 58/209 | 58 | +1.25 | 7 |
| +30s | 51/209 | 51 | -15.90 | 10 |
- 3:00 left: 38 trades, win 74%, P&L -8.94
- 2:00 left: 39 trades, win 95%, P&L +103.65

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 2 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.055, below 0 on 24/77
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

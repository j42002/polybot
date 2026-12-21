# SAFE forward test (safe5)

Updated 2026-12-21 11:04 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 102/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 258 · settled: 258 · **trades at +10s: 102** · no trade (moved out of the 55-85c band or unconfirmed): 156
- Win rate **84.3%** vs break-even 76.2% (price paid + fee)
- **P&L after fees +124.31** at $10 a trade · per settled signal +0.48 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (61 blocks, used for the verdict): +0.24 to +2.19 · simple (diagnostic): +0.22 to +2.22
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +120.49

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 143/258 | 143 | +238.00 | 6 |
| +10s (primary) | 102/258 | 102 | +124.31 | 7 |
| +20s | 74/258 | 74 | -8.45 | 8 |
| +30s | 66/258 | 66 | -27.66 | 11 |
- 3:00 left: 48 trades, win 75%, P&L -2.54
- 2:00 left: 54 trades, win 93%, P&L +126.85

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.78s, max 1.43s
- Market lookup failed: 3 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.057, below 0 on 31/102
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

# SAFE forward test (safe5)

Updated 2026-12-19 09:05 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 83/100 (no verdict) · research target 83/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 222 · settled: 222 · **trades at +10s: 83** · no trade (moved out of the 55-85c band or unconfirmed): 139
- Win rate **85.5%** vs break-even 76.1% (price paid + fee)
- **P&L after fees +116.53** at $10 a trade · per settled signal +0.52 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (50 blocks, used for the verdict): +0.30 to +2.51 · simple (diagnostic): +0.33 to +2.48
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +113.41

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 119/222 | 119 | +207.50 | 6 |
| +10s (primary) | 83/222 | 83 | +116.53 | 7 |
| +20s | 61/222 | 61 | +8.38 | 8 |
| +30s | 54/222 | 54 | -8.77 | 11 |
- 3:00 left: 40 trades, win 75%, P&L -2.22
- 2:00 left: 43 trades, win 95%, P&L +118.75

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.78s, max 1.43s
- Market lookup failed: 3 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.058, below 0 on 25/83
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

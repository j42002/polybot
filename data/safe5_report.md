# SAFE forward test (safe5)

Updated 2026-12-20 22:10 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 97/100 (no verdict) · research target 97/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 248 · settled: 245 · **trades at +10s: 97** · no trade (moved out of the 55-85c band or unconfirmed): 148
- Win rate **84.5%** vs break-even 75.8% (price paid + fee)
- **P&L after fees +125.40** at $10 a trade · per settled signal +0.51 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (58 blocks, used for the verdict): +0.29 to +2.30 · simple (diagnostic): +0.27 to +2.31
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +121.72

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 138/248 | 136 | +231.56 | 6 |
| +10s (primary) | 98/248 | 97 | +125.40 | 7 |
| +20s | 70/248 | 70 | -4.75 | 8 |
| +30s | 62/248 | 62 | -23.96 | 11 |
- 3:00 left: 46 trades, win 76%, P&L +6.01
- 2:00 left: 51 trades, win 92%, P&L +119.39

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.78s, max 1.43s
- Market lookup failed: 3 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.058, below 0 on 28/97
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

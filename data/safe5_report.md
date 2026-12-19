# SAFE forward test (safe5)

Updated 2026-12-19 14:47 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 85/100 (no verdict) · research target 85/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 227 · settled: 227 · **trades at +10s: 85** · no trade (moved out of the 55-85c band or unconfirmed): 142
- Win rate **84.7%** vs break-even 76.1% (price paid + fee)
- **P&L after fees +108.18** at $10 a trade · per settled signal +0.48 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (50 blocks, used for the verdict): +0.18 to +2.37 · simple (diagnostic): +0.19 to +2.36
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +104.98

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 122/227 | 122 | +203.39 | 6 |
| +10s (primary) | 85/227 | 85 | +108.18 | 7 |
| +20s | 63/227 | 63 | +2.41 | 8 |
| +30s | 56/227 | 56 | -14.74 | 11 |
- 3:00 left: 42 trades, win 74%, P&L -10.57
- 2:00 left: 43 trades, win 95%, P&L +118.75

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.78s, max 1.43s
- Market lookup failed: 3 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.058, below 0 on 25/85
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

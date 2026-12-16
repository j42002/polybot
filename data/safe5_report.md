# SAFE forward test (safe5)

Updated 2026-12-16 23:08 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 67/100 (no verdict) · research target 67/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 183 · settled: 183 · **trades at +10s: 67** · no trade (moved out of the 55-85c band or unconfirmed): 116
- Win rate **83.6%** vs break-even 75.8% (price paid + fee)
- **P&L after fees +78.60** at $10 a trade · per settled signal +0.43 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (38 blocks, used for the verdict): -0.12 to +2.46 · simple (diagnostic): -0.08 to +2.43
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +76.05

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 96/183 | 96 | +184.75 | 5 |
| +10s (primary) | 67/183 | 67 | +78.60 | 6 |
| +20s | 50/183 | 50 | -5.38 | 6 |
| +30s | 43/183 | 43 | -22.97 | 9 |
- 3:00 left: 33 trades, win 73%, P&L -10.16
- 2:00 left: 34 trades, win 94%, P&L +88.76

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 2 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.058, below 0 on 19/67
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

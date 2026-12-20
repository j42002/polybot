# SAFE forward test (safe5)

Updated 2026-12-20 16:27 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 96/100 (no verdict) · research target 96/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 243 · settled: 243 · **trades at +10s: 96** · no trade (moved out of the 55-85c band or unconfirmed): 147
- Win rate **84.4%** vs break-even 75.9% (price paid + fee)
- **P&L after fees +121.20** at $10 a trade · per settled signal +0.50 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (57 blocks, used for the verdict): +0.25 to +2.28 · simple (diagnostic): +0.23 to +2.29
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +117.57

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 134/243 | 134 | +223.55 | 6 |
| +10s (primary) | 96/243 | 96 | +121.20 | 7 |
| +20s | 70/243 | 70 | -4.75 | 8 |
| +30s | 62/243 | 62 | -23.96 | 11 |
- 3:00 left: 45 trades, win 76%, P&L +1.81
- 2:00 left: 51 trades, win 92%, P&L +119.39

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.78s, max 1.43s
- Market lookup failed: 3 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.058, below 0 on 28/96
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

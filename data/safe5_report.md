# SAFE forward test (safe5)

Updated 2026-12-20 05:59 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 93/100 (no verdict) · research target 93/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 239 · settled: 239 · **trades at +10s: 93** · no trade (moved out of the 55-85c band or unconfirmed): 146
- Win rate **83.9%** vs break-even 75.8% (price paid + fee)
- **P&L after fees +112.15** at $10 a trade · per settled signal +0.47 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (55 blocks, used for the verdict): +0.16 to +2.25 · simple (diagnostic): +0.15 to +2.27
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +108.61

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 131/239 | 131 | +214.50 | 6 |
| +10s (primary) | 93/239 | 93 | +112.15 | 7 |
| +20s | 68/239 | 68 | -8.52 | 8 |
| +30s | 61/239 | 61 | -25.71 | 11 |
- 3:00 left: 45 trades, win 76%, P&L +1.81
- 2:00 left: 48 trades, win 92%, P&L +110.34

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.78s, max 1.43s
- Market lookup failed: 3 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.058, below 0 on 27/93
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

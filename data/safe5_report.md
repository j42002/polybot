# SAFE forward test (safe5)

Updated 2026-12-20 05:02 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 92/100 (no verdict) · research target 92/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 238 · settled: 238 · **trades at +10s: 92** · no trade (moved out of the 55-85c band or unconfirmed): 146
- Win rate **83.7%** vs break-even 75.8% (price paid + fee)
- **P&L after fees +109.69** at $10 a trade · per settled signal +0.46 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (55 blocks, used for the verdict): +0.13 to +2.25 · simple (diagnostic): +0.12 to +2.26
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +106.18

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 130/238 | 130 | +212.04 | 6 |
| +10s (primary) | 92/238 | 92 | +109.69 | 7 |
| +20s | 67/238 | 67 | -10.27 | 8 |
| +30s | 60/238 | 60 | -27.46 | 11 |
- 3:00 left: 45 trades, win 76%, P&L +1.81
- 2:00 left: 47 trades, win 91%, P&L +107.88

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.78s, max 1.43s
- Market lookup failed: 3 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.061, below 0 on 26/92
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

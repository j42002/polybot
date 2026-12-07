# SAFE forward test (safe5)

Updated 2026-12-07 03:51 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 15/100 (no verdict) · research target 15/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 51 · settled: 50 · **trades at +10s: 15** · no trade (moved out of the 55-85c band or unconfirmed): 35
- Win rate **86.7%** vs break-even 75.0% (price paid + fee)
- **P&L after fees +24.34** at $10 a trade · per settled signal +0.49 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (9 blocks, used for the verdict): -0.47 to +3.72 · simple (diagnostic): -0.91 to +4.15
- Max drawdown -20.58 · fee 0.11 sensitivity (not judged): +23.73

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 23/51 | 23 | +68.03 | 4 |
| +10s (primary) | 15/51 | 15 | +24.34 | 5 |
| +20s | 13/51 | 13 | +6.88 | 5 |
| +30s | 12/51 | 12 | +1.83 | 7 |
- 3:00 left: 11 trades, win 91%, P&L +23.45
- 2:00 left: 4 trades, win 75%, P&L +0.89

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.71s, max 1.4s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.052, below 0 on 5/15
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

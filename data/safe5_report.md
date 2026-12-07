# SAFE forward test (safe5)

Updated 2026-12-07 01:57 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 13/100 (no verdict) · research target 13/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 48 · settled: 48 · **trades at +10s: 13** · no trade (moved out of the 55-85c band or unconfirmed): 35
- Win rate **84.6%** vs break-even 74.0% (price paid + fee)
- **P&L after fees +19.45** at $10 a trade · per settled signal +0.41 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (8 blocks, used for the verdict): -0.92 to +3.91 · simple (diagnostic): -1.43 to +4.42
- Max drawdown -20.58 · fee 0.11 sensitivity (not judged): +18.90

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 21/48 | 21 | +63.14 | 4 |
| +10s (primary) | 13/48 | 13 | +19.45 | 5 |
| +20s | 11/48 | 11 | +3.37 | 5 |
| +30s | 10/48 | 10 | -1.68 | 7 |
- 3:00 left: 9 trades, win 89%, P&L +18.56
- 2:00 left: 4 trades, win 75%, P&L +0.89

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.71s, max 1.4s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.052, below 0 on 4/13
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

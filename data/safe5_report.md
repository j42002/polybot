# SAFE forward test (safe5)

Updated 2026-12-07 23:46 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 18/100 (no verdict) · research target 18/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 59 · settled: 59 · **trades at +10s: 18** · no trade (moved out of the 55-85c band or unconfirmed): 41
- Win rate **83.3%** vs break-even 75.4% (price paid + fee)
- **P&L after fees +20.43** at $10 a trade · per settled signal +0.35 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (11 blocks, used for the verdict): -1.08 to +3.35 · simple (diagnostic): -1.35 to +3.62
- Max drawdown -20.58 · fee 0.11 sensitivity (not judged): +19.72

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 27/59 | 27 | +67.56 | 4 |
| +10s (primary) | 18/59 | 18 | +20.43 | 5 |
| +20s | 16/59 | 16 | +2.97 | 5 |
| +30s | 14/59 | 14 | -6.08 | 8 |
- 3:00 left: 13 trades, win 85%, P&L +15.54
- 2:00 left: 5 trades, win 80%, P&L +4.89

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.71s, max 1.4s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.052, below 0 on 7/18
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

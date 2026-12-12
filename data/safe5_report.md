# SAFE forward test (safe5)

Updated 2026-12-12 21:23 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 41/100 (no verdict) · research target 41/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 123 · settled: 123 · **trades at +10s: 41** · no trade (moved out of the 55-85c band or unconfirmed): 82
- Win rate **78.0%** vs break-even 75.6% (price paid + fee)
- **P&L after fees +19.08** at $10 a trade · per settled signal +0.16 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (26 blocks, used for the verdict): -1.07 to +2.00 · simple (diagnostic): -1.34 to +2.27
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +17.52

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 58/123 | 58 | +96.92 | 4 |
| +10s (primary) | 41/123 | 41 | +19.08 | 5 |
| +20s | 33/123 | 33 | -28.95 | 5 |
| +30s | 29/123 | 29 | -30.92 | 8 |
- 3:00 left: 27 trades, win 74%, P&L -2.92
- 2:00 left: 14 trades, win 86%, P&L +22.00

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.79s, max 1.43s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.052, below 0 on 12/41
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

# SAFE forward test (safe5)

Updated 2026-12-27 01:15 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 141/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 337 · settled: 337 · **trades at +10s: 141** · no trade (moved out of the 55-85c band or unconfirmed): 196
- Win rate **85.1%** vs break-even 76.4% (price paid + fee)
- **P&L after fees +181.49** at $10 a trade · per settled signal +0.54 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (82 blocks, used for the verdict): +0.45 to +2.12 · simple (diagnostic): +0.46 to +2.11
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +176.24

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 193/337 | 193 | +340.53 | 8 |
| +10s (primary) | 141/337 | 141 | +181.49 | 9 |
| +20s | 104/337 | 104 | +3.81 | 11 |
| +30s | 92/337 | 92 | -13.00 | 14 |
- 3:00 left: 70 trades, win 80%, P&L +34.20
- 2:00 left: 71 trades, win 90%, P&L +147.29

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 5 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.054, below 0 on 46/141
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

# SAFE forward test (safe5)

Updated 2026-12-27 05:03 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 144/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 344 · settled: 343 · **trades at +10s: 144** · no trade (moved out of the 55-85c band or unconfirmed): 199
- Win rate **84.7%** vs break-even 76.3% (price paid + fee)
- **P&L after fees +180.20** at $10 a trade · per settled signal +0.53 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (83 blocks, used for the verdict): +0.43 to +2.07 · simple (diagnostic): +0.43 to +2.08
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +174.82

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 199/344 | 198 | +318.57 | 9 |
| +10s (primary) | 145/344 | 144 | +180.20 | 10 |
| +20s | 107/344 | 106 | -0.92 | 12 |
| +30s | 95/344 | 94 | -17.88 | 15 |
- 3:00 left: 70 trades, win 80%, P&L +34.20
- 2:00 left: 74 trades, win 89%, P&L +146.00

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 6 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.056, below 0 on 46/144
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

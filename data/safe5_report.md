# SAFE forward test (safe5)

Updated 2027-01-01 08:37 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 181/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 411 · settled: 411 · **trades at +10s: 181** · no trade (moved out of the 55-85c band or unconfirmed): 230
- Win rate **85.6%** vs break-even 76.0% (price paid + fee)
- **P&L after fees +258.20** at $10 a trade · per settled signal +0.63 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (104 blocks, used for the verdict): +0.70 to +2.15 · simple (diagnostic): +0.71 to +2.15
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +251.35

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 243/411 | 243 | +419.97 | 11 |
| +10s (primary) | 181/411 | 181 | +258.20 | 13 |
| +20s | 127/411 | 127 | +28.77 | 15 |
| +30s | 110/411 | 110 | -13.61 | 19 |
- 3:00 left: 86 trades, win 81%, P&L +59.16
- 2:00 left: 95 trades, win 89%, P&L +199.04

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.75s, max 1.43s
- Market lookup failed: 8 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.062, below 0 on 52/181
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

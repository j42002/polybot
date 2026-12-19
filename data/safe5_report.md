# SAFE forward test (safe5)

Updated 2026-12-19 02:25 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 79/100 (no verdict) · research target 79/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 215 · settled: 215 · **trades at +10s: 79** · no trade (moved out of the 55-85c band or unconfirmed): 136
- Win rate **84.8%** vs break-even 76.4% (price paid + fee)
- **P&L after fees +99.43** at $10 a trade · per settled signal +0.46 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (48 blocks, used for the verdict): +0.12 to +2.40 · simple (diagnostic): +0.14 to +2.37
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +96.49

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 114/215 | 114 | +200.75 | 6 |
| +10s (primary) | 79/215 | 79 | +99.43 | 7 |
| +20s | 59/215 | 59 | +2.87 | 8 |
| +30s | 52/215 | 52 | -14.28 | 11 |
- 3:00 left: 39 trades, win 74%, P&L -5.84
- 2:00 left: 40 trades, win 95%, P&L +105.27

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.78s, max 1.43s
- Market lookup failed: 3 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.055, below 0 on 25/79
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

# SAFE forward test (safe5)

Updated 2026-12-17 09:34 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 70/100 (no verdict) · research target 70/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 193 · settled: 193 · **trades at +10s: 70** · no trade (moved out of the 55-85c band or unconfirmed): 123
- Win rate **84.3%** vs break-even 75.9% (price paid + fee)
- **P&L after fees +87.79** at $10 a trade · per settled signal +0.45 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (41 blocks, used for the verdict): +0.02 to +2.49 · simple (diagnostic): +0.05 to +2.46
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +85.14

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 103/193 | 103 | +197.87 | 5 |
| +10s (primary) | 70/193 | 70 | +87.79 | 6 |
| +20s | 53/193 | 53 | +1.46 | 6 |
| +30s | 46/193 | 46 | -15.69 | 9 |
- 3:00 left: 35 trades, win 74%, P&L -2.86
- 2:00 left: 35 trades, win 94%, P&L +90.65

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 2 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.058, below 0 on 21/70
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

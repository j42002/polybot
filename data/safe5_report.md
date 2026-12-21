# SAFE forward test (safe5)

Updated 2026-12-21 05:21 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 100/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 252 · settled: 252 · **trades at +10s: 100** · no trade (moved out of the 55-85c band or unconfirmed): 152
- Win rate **85.0%** vs break-even 76.0% (price paid + fee)
- **P&L after fees +132.86** at $10 a trade · per settled signal +0.53 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (60 blocks, used for the verdict): +0.35 to +2.31 · simple (diagnostic): +0.34 to +2.32
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +129.09

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 140/252 | 140 | +244.54 | 6 |
| +10s (primary) | 100/252 | 100 | +132.86 | 7 |
| +20s | 72/252 | 72 | +0.10 | 8 |
| +30s | 64/252 | 64 | -19.11 | 11 |
- 3:00 left: 46 trades, win 76%, P&L +6.01
- 2:00 left: 54 trades, win 93%, P&L +126.85

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.78s, max 1.43s
- Market lookup failed: 3 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.058, below 0 on 29/100
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

# SAFE forward test (safe5)

Updated 2026-12-15 03:28 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 57/100 (no verdict) · research target 57/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 157 · settled: 157 · **trades at +10s: 57** · no trade (moved out of the 55-85c band or unconfirmed): 100
- Win rate **80.7%** vs break-even 75.9% (price paid + fee)
- **P&L after fees +43.57** at $10 a trade · per settled signal +0.28 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (32 blocks, used for the verdict): -0.71 to +2.24 · simple (diagnostic): -0.68 to +2.21
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +41.42

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 82/157 | 82 | +129.19 | 5 |
| +10s (primary) | 57/157 | 57 | +43.57 | 6 |
| +20s | 46/157 | 46 | -18.01 | 6 |
| +30s | 40/157 | 40 | -29.81 | 9 |
- 3:00 left: 30 trades, win 70%, P&L -19.76
- 2:00 left: 27 trades, win 93%, P&L +63.33

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.79s, max 1.43s
- Market lookup failed: 2 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.053, below 0 on 17/57
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

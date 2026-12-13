# SAFE forward test (safe5)

Updated 2026-12-13 10:41 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 51/100 (no verdict) · research target 51/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 137 · settled: 137 · **trades at +10s: 51** · no trade (moved out of the 55-85c band or unconfirmed): 86
- Win rate **82.4%** vs break-even 75.9% (price paid + fee)
- **P&L after fees +50.27** at $10 a trade · per settled signal +0.37 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (29 blocks, used for the verdict): -0.38 to +2.35 · simple (diagnostic): -0.50 to +2.47
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +48.34

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 69/137 | 69 | +119.95 | 5 |
| +10s (primary) | 51/137 | 51 | +50.27 | 6 |
| +20s | 41/137 | 41 | -6.04 | 6 |
| +30s | 35/137 | 35 | -18.67 | 9 |
- 3:00 left: 28 trades, win 75%, P&L +0.70
- 2:00 left: 23 trades, win 91%, P&L +49.57

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.79s, max 1.43s
- Market lookup failed: 2 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.054, below 0 on 15/51
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

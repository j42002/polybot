# SAFE forward test (safe5)

Updated 2026-12-13 14:28 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 52/100 (no verdict) · research target 52/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 139 · settled: 139 · **trades at +10s: 52** · no trade (moved out of the 55-85c band or unconfirmed): 87
- Win rate **82.7%** vs break-even 76.0% (price paid + fee)
- **P&L after fees +52.29** at $10 a trade · per settled signal +0.38 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (29 blocks, used for the verdict): -0.34 to +2.35 · simple (diagnostic): -0.45 to +2.46
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +50.34

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 71/139 | 71 | +129.68 | 5 |
| +10s (primary) | 52/139 | 52 | +52.29 | 6 |
| +20s | 42/139 | 42 | -4.02 | 6 |
| +30s | 36/139 | 36 | -16.65 | 9 |
- 3:00 left: 28 trades, win 75%, P&L +0.70
- 2:00 left: 24 trades, win 92%, P&L +51.59

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.79s, max 1.43s
- Market lookup failed: 2 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.054, below 0 on 16/52
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

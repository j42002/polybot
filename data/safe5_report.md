# SAFE forward test (safe5)

Updated 2026-12-13 02:08 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 44/100 (no verdict) · research target 44/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 127 · settled: 127 · **trades at +10s: 44** · no trade (moved out of the 55-85c band or unconfirmed): 83
- Win rate **79.5%** vs break-even 75.5% (price paid + fee)
- **P&L after fees +30.15** at $10 a trade · per settled signal +0.24 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (27 blocks, used for the verdict): -0.83 to +2.20 · simple (diagnostic): -1.02 to +2.39
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +28.47

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 61/127 | 61 | +107.99 | 4 |
| +10s (primary) | 44/127 | 44 | +30.15 | 5 |
| +20s | 36/127 | 36 | -21.54 | 5 |
| +30s | 32/127 | 32 | -25.38 | 8 |
- 3:00 left: 28 trades, win 75%, P&L +0.70
- 2:00 left: 16 trades, win 88%, P&L +29.45

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.79s, max 1.43s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.054, below 0 on 13/44
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

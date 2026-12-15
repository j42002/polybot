# SAFE forward test (safe5)

Updated 2026-12-15 00:38 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 56/100 (no verdict) · research target 56/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 156 · settled: 156 · **trades at +10s: 56** · no trade (moved out of the 55-85c band or unconfirmed): 100
- Win rate **80.4%** vs break-even 76.1% (price paid + fee)
- **P&L after fees +38.29** at $10 a trade · per settled signal +0.25 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (32 blocks, used for the verdict): -0.80 to +2.17 · simple (diagnostic): -0.78 to +2.15
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +36.19

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 81/156 | 81 | +123.91 | 5 |
| +10s (primary) | 56/156 | 56 | +38.29 | 6 |
| +20s | 46/156 | 46 | -18.01 | 6 |
| +30s | 40/156 | 40 | -29.81 | 9 |
- 3:00 left: 30 trades, win 70%, P&L -19.76
- 2:00 left: 26 trades, win 92%, P&L +58.05

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.79s, max 1.43s
- Market lookup failed: 2 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.053, below 0 on 17/56
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

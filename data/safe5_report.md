# SAFE forward test (safe5)

Updated 2026-12-18 07:24 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 74/100 (no verdict) · research target 74/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 205 · settled: 205 · **trades at +10s: 74** · no trade (moved out of the 55-85c band or unconfirmed): 131
- Win rate **85.1%** vs break-even 76.1% (price paid + fee)
- **P&L after fees +98.97** at $10 a trade · per settled signal +0.48 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (45 blocks, used for the verdict): +0.16 to +2.51 · simple (diagnostic): +0.19 to +2.49
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +96.19

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 109/205 | 109 | +201.56 | 5 |
| +10s (primary) | 74/205 | 74 | +98.97 | 6 |
| +20s | 56/205 | 56 | +7.97 | 7 |
| +30s | 49/205 | 49 | -9.18 | 10 |
- 3:00 left: 36 trades, win 75%, P&L -1.24
- 2:00 left: 38 trades, win 95%, P&L +100.21

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 2 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.055, below 0 on 23/74
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

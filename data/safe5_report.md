# SAFE forward test (safe5)

Updated 2026-12-31 06:53 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 172/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 395 · settled: 395 · **trades at +10s: 172** · no trade (moved out of the 55-85c band or unconfirmed): 223
- Win rate **86.0%** vs break-even 75.9% (price paid + fee)
- **P&L after fees +257.46** at $10 a trade · per settled signal +0.65 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (99 blocks, used for the verdict): +0.76 to +2.24 · simple (diagnostic): +0.76 to +2.23
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +250.93

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 232/395 | 232 | +426.97 | 11 |
| +10s (primary) | 172/395 | 172 | +257.46 | 13 |
| +20s | 121/395 | 121 | +39.43 | 15 |
| +30s | 104/395 | 104 | -2.95 | 19 |
- 3:00 left: 82 trades, win 82%, P&L +59.15
- 2:00 left: 90 trades, win 90%, P&L +198.31

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.76s, max 1.43s
- Market lookup failed: 8 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.062, below 0 on 49/172
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

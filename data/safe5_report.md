# SAFE forward test (safe5)

Updated 2026-12-31 12:37 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 174/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 397 · settled: 397 · **trades at +10s: 174** · no trade (moved out of the 55-85c band or unconfirmed): 223
- Win rate **86.2%** vs break-even 75.9% (price paid + fee)
- **P&L after fees +263.58** at $10 a trade · per settled signal +0.66 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (100 blocks, used for the verdict): +0.78 to +2.25 · simple (diagnostic): +0.79 to +2.24
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +256.98

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 234/397 | 234 | +433.09 | 11 |
| +10s (primary) | 174/397 | 174 | +263.58 | 13 |
| +20s | 122/397 | 122 | +41.74 | 15 |
| +30s | 105/397 | 105 | -0.64 | 19 |
- 3:00 left: 83 trades, win 82%, P&L +62.96
- 2:00 left: 91 trades, win 90%, P&L +200.62

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.76s, max 1.43s
- Market lookup failed: 8 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.062, below 0 on 50/174
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

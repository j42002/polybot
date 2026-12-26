# SAFE forward test (safe5)

Updated 2026-12-26 02:24 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 132/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 324 · settled: 324 · **trades at +10s: 132** · no trade (moved out of the 55-85c band or unconfirmed): 192
- Win rate **85.6%** vs break-even 76.5% (price paid + fee)
- **P&L after fees +177.43** at $10 a trade · per settled signal +0.55 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (77 blocks, used for the verdict): +0.49 to +2.20 · simple (diagnostic): +0.50 to +2.19
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +172.55

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 183/324 | 183 | +334.51 | 8 |
| +10s (primary) | 132/324 | 132 | +177.43 | 9 |
| +20s | 96/324 | 96 | +3.35 | 11 |
| +30s | 86/324 | 86 | -19.28 | 14 |
- 3:00 left: 67 trades, win 79%, P&L +22.36
- 2:00 left: 65 trades, win 92%, P&L +155.07

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.76s, max 1.43s
- Market lookup failed: 5 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.053, below 0 on 45/132
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

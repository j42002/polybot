# SAFE forward test (safe5)

Updated 2026-12-27 03:09 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 143/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 341 · settled: 341 · **trades at +10s: 143** · no trade (moved out of the 55-85c band or unconfirmed): 198
- Win rate **84.6%** vs break-even 76.4% (price paid + fee)
- **P&L after fees +174.68** at $10 a trade · per settled signal +0.51 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (82 blocks, used for the verdict): +0.40 to +2.05 · simple (diagnostic): +0.39 to +2.05
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +169.35

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 196/341 | 196 | +323.32 | 9 |
| +10s (primary) | 143/341 | 143 | +174.68 | 10 |
| +20s | 105/341 | 105 | -6.44 | 12 |
| +30s | 93/341 | 93 | -23.40 | 15 |
- 3:00 left: 70 trades, win 80%, P&L +34.20
- 2:00 left: 73 trades, win 89%, P&L +140.48

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 6 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.055, below 0 on 46/143
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

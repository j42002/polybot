# SAFE forward test (safe5)

Updated 2026-12-25 15:56 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 127/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 313 · settled: 313 · **trades at +10s: 127** · no trade (moved out of the 55-85c band or unconfirmed): 186
- Win rate **85.0%** vs break-even 76.8% (price paid + fee)
- **P&L after fees +155.39** at $10 a trade · per settled signal +0.50 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (75 blocks, used for the verdict): +0.35 to +2.10 · simple (diagnostic): +0.35 to +2.09
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +150.75

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 176/313 | 176 | +307.20 | 7 |
| +10s (primary) | 127/313 | 127 | +155.39 | 8 |
| +20s | 94/313 | 94 | -3.02 | 10 |
| +30s | 85/313 | 85 | -21.45 | 13 |
- 3:00 left: 65 trades, win 78%, P&L +13.75
- 2:00 left: 62 trades, win 92%, P&L +141.64

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.75s, max 1.43s
- Market lookup failed: 4 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.047, below 0 on 45/127
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

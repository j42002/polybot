# SAFE forward test (safe5)

Updated 2026-12-25 12:07 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 126/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 312 · settled: 312 · **trades at +10s: 126** · no trade (moved out of the 55-85c band or unconfirmed): 186
- Win rate **84.9%** vs break-even 76.8% (price paid + fee)
- **P&L after fees +151.77** at $10 a trade · per settled signal +0.49 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (74 blocks, used for the verdict): +0.33 to +2.08 · simple (diagnostic): +0.33 to +2.08
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +147.17

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 175/312 | 175 | +303.58 | 7 |
| +10s (primary) | 126/312 | 126 | +151.77 | 8 |
| +20s | 93/312 | 93 | -5.48 | 10 |
| +30s | 84/312 | 84 | -23.91 | 13 |
- 3:00 left: 65 trades, win 78%, P&L +13.75
- 2:00 left: 61 trades, win 92%, P&L +138.02

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.75s, max 1.43s
- Market lookup failed: 4 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.047, below 0 on 45/126
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

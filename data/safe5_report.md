# SAFE forward test (safe5)

Updated 2026-12-25 20:41 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 130/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 318 · settled: 318 · **trades at +10s: 130** · no trade (moved out of the 55-85c band or unconfirmed): 188
- Win rate **85.4%** vs break-even 76.6% (price paid + fee)
- **P&L after fees +168.82** at $10 a trade · per settled signal +0.53 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (76 blocks, used for the verdict): +0.43 to +2.16 · simple (diagnostic): +0.45 to +2.15
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +164.03

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 180/318 | 180 | +323.73 | 7 |
| +10s (primary) | 130/318 | 130 | +168.82 | 8 |
| +20s | 96/318 | 96 | +3.35 | 10 |
| +30s | 86/318 | 86 | -19.28 | 13 |
- 3:00 left: 65 trades, win 78%, P&L +13.75
- 2:00 left: 65 trades, win 92%, P&L +155.07

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.75s, max 1.43s
- Market lookup failed: 4 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.053, below 0 on 45/130
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

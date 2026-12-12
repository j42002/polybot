# SAFE forward test (safe5)

Updated 2026-12-12 02:25 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 31/100 (no verdict) · research target 31/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 108 · settled: 107 · **trades at +10s: 31** · no trade (moved out of the 55-85c band or unconfirmed): 76
- Win rate **77.4%** vs break-even 75.9% (price paid + fee)
- **P&L after fees +13.74** at $10 a trade · per settled signal +0.13 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (22 blocks, used for the verdict): -1.48 to +2.36 · simple (diagnostic): -1.67 to +2.56
- Max drawdown -25.75 · fee 0.11 sensitivity (not judged): +12.58

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 47/108 | 47 | +86.71 | 4 |
| +10s (primary) | 31/108 | 31 | +13.74 | 5 |
| +20s | 24/108 | 24 | -27.85 | 5 |
| +30s | 22/108 | 22 | -35.43 | 8 |
- 3:00 left: 20 trades, win 75%, P&L +0.82
- 2:00 left: 11 trades, win 82%, P&L +12.92

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.79s, max 1.43s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.046, below 0 on 10/31
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

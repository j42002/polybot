# SAFE forward test (safe5)

Updated 2026-12-26 03:21 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 133/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 325 · settled: 325 · **trades at +10s: 133** · no trade (moved out of the 55-85c band or unconfirmed): 192
- Win rate **85.7%** vs break-even 76.6% (price paid + fee)
- **P&L after fees +179.45** at $10 a trade · per settled signal +0.55 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (78 blocks, used for the verdict): +0.50 to +2.20 · simple (diagnostic): +0.51 to +2.19
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +174.55

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 184/325 | 184 | +336.53 | 8 |
| +10s (primary) | 133/325 | 133 | +179.45 | 9 |
| +20s | 97/325 | 97 | +5.37 | 11 |
| +30s | 87/325 | 87 | -17.26 | 14 |
- 3:00 left: 67 trades, win 79%, P&L +22.36
- 2:00 left: 66 trades, win 92%, P&L +157.09

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.76s, max 1.43s
- Market lookup failed: 5 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.053, below 0 on 46/133
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

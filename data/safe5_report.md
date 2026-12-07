# SAFE forward test (safe5)

Updated 2026-12-07 14:17 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 16/100 (no verdict) · research target 16/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 54 · settled: 54 · **trades at +10s: 16** · no trade (moved out of the 55-85c band or unconfirmed): 38
- Win rate **81.2%** vs break-even 75.2% (price paid + fee)
- **P&L after fees +14.12** at $10 a trade · per settled signal +0.26 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (10 blocks, used for the verdict): -1.57 to +3.33 · simple (diagnostic): -1.89 to +3.66
- Max drawdown -20.58 · fee 0.11 sensitivity (not judged): +13.48

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 24/54 | 24 | +57.81 | 4 |
| +10s (primary) | 16/54 | 16 | +14.12 | 5 |
| +20s | 14/54 | 14 | -3.34 | 5 |
| +30s | 13/54 | 13 | -8.39 | 7 |
- 3:00 left: 12 trades, win 83%, P&L +13.23
- 2:00 left: 4 trades, win 75%, P&L +0.89

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.7s, max 1.4s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.052, below 0 on 6/16
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

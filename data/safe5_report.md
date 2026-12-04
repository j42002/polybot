# SAFE forward test (safe5)

Updated 2026-12-04 18:58 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 5/100 (no verdict) · research target 5/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 19 · settled: 19 · **trades at +10s: 5** · no trade (moved out of the 55-85c band or unconfirmed): 14
- Win rate **100.0%** vs break-even 75.2% (price paid + fee)
- **P&L after fees +17.33** at $10 a trade · per settled signal +0.91 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (4 blocks, used for the verdict): +2.19 to +4.74 · simple (diagnostic): +2.41 to +4.52
- Max drawdown -0.00 · fee 0.11 sensitivity (not judged): +17.13

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 10/19 | 10 | +39.68 | 1 |
| +10s (primary) | 5/19 | 5 | +17.33 | 2 |
| +20s | 4/19 | 4 | +11.33 | 2 |
| +30s | 3/19 | 3 | +6.28 | 2 |
- 3:00 left: 4 trades, win 100%, P&L +13.33
- 2:00 left: 1 trades, win 100%, P&L +4.00

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.74s, max 1.4s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.052, below 0 on 2/5
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

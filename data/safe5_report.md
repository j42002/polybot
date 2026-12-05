# SAFE forward test (safe5)

Updated 2026-12-05 03:30 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 9/100 (no verdict) · research target 9/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 26 · settled: 26 · **trades at +10s: 9** · no trade (moved out of the 55-85c band or unconfirmed): 17
- Win rate **88.9%** vs break-even 77.0% (price paid + fee)
- **P&L after fees +14.68** at $10 a trade · per settled signal +0.56 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (5 blocks, used for the verdict): -1.42 to +4.68 · simple (diagnostic): -1.35 to +4.62
- Max drawdown -10.25 · fee 0.11 sensitivity (not judged): +14.34

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 14/26 | 14 | +46.35 | 1 |
| +10s (primary) | 9/26 | 9 | +14.68 | 2 |
| +20s | 8/26 | 8 | +9.34 | 2 |
| +30s | 7/26 | 7 | +4.29 | 2 |
- 3:00 left: 7 trades, win 86%, P&L +8.07
- 2:00 left: 2 trades, win 100%, P&L +6.61

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.69s, max 1.4s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.042, below 0 on 4/9
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

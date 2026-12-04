# SAFE forward test (safe5)

Updated 2026-12-04 19:55 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 7/100 (no verdict) · research target 7/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 21 · settled: 21 · **trades at +10s: 7** · no trade (moved out of the 55-85c band or unconfirmed): 14
- Win rate **100.0%** vs break-even 76.7% (price paid + fee)
- **P&L after fees +22.32** at $10 a trade · per settled signal +1.06 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (4 blocks, used for the verdict): +2.54 to +3.84 · simple (diagnostic): +2.34 to +4.04
- Max drawdown -0.00 · fee 0.11 sensitivity (not judged): +22.05

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 12/21 | 12 | +53.99 | 1 |
| +10s (primary) | 7/21 | 7 | +22.32 | 2 |
| +20s | 6/21 | 6 | +16.32 | 2 |
| +30s | 5/21 | 5 | +11.27 | 2 |
- 3:00 left: 6 trades, win 100%, P&L +18.32
- 2:00 left: 1 trades, win 100%, P&L +4.00

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.7s, max 1.4s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.044, below 0 on 3/7
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

# SAFE forward test (safe5)

Updated 2026-12-05 09:11 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 10/100 (no verdict) · research target 10/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 29 · settled: 29 · **trades at +10s: 10** · no trade (moved out of the 55-85c band or unconfirmed): 19
- Win rate **80.0%** vs break-even 76.0% (price paid + fee)
- **P&L after fees +4.35** at $10 a trade · per settled signal +0.15 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (6 blocks, used for the verdict): -3.30 to +4.17 · simple (diagnostic): -3.12 to +3.99
- Max drawdown -20.58 · fee 0.11 sensitivity (not judged): +3.96

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 15/29 | 15 | +36.02 | 1 |
| +10s (primary) | 10/29 | 10 | +4.35 | 2 |
| +20s | 9/29 | 9 | -0.84 | 2 |
| +30s | 8/29 | 8 | -5.89 | 2 |
- 3:00 left: 7 trades, win 86%, P&L +8.07
- 2:00 left: 3 trades, win 67%, P&L -3.72

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.69s, max 1.4s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.044, below 0 on 4/10
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

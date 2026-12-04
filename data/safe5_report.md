# SAFE forward test (safe5)

Updated 2026-12-04 08:33 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 3/100 (no verdict) · research target 3/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 14 · settled: 14 · **trades at +10s: 3** · no trade (moved out of the 55-85c band or unconfirmed): 11
- Win rate **100.0%** vs break-even 74.9% (price paid + fee)
- **P&L after fees +10.39** at $10 a trade · per settled signal +0.74 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (3 blocks, used for the verdict): +2.75 to +4.18 · simple (diagnostic): +2.75 to +4.18
- Max drawdown -0.00 · fee 0.11 sensitivity (not judged): +10.27

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 7/14 | 7 | +28.74 | 1 |
| +10s (primary) | 3/14 | 3 | +10.39 | 2 |
| +20s | 2/14 | 2 | +4.39 | 2 |
| +30s | 2/14 | 2 | +4.39 | 2 |
- 3:00 left: 2 trades, win 100%, P&L +6.39
- 2:00 left: 1 trades, win 100%, P&L +4.00

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.7s, max 1.19s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.052, below 0 on 1/3
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

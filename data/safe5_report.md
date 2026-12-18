# SAFE forward test (safe5)

Updated 2026-12-18 09:18 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 75/100 (no verdict) · research target 75/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 206 · settled: 206 · **trades at +10s: 75** · no trade (moved out of the 55-85c band or unconfirmed): 131
- Win rate **85.3%** vs break-even 76.2% (price paid + fee)
- **P&L after fees +101.43** at $10 a trade · per settled signal +0.49 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (46 blocks, used for the verdict): +0.19 to +2.51 · simple (diagnostic): +0.22 to +2.49
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +98.62

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 110/206 | 110 | +204.02 | 5 |
| +10s (primary) | 75/206 | 75 | +101.43 | 6 |
| +20s | 56/206 | 56 | +7.97 | 7 |
| +30s | 49/206 | 49 | -9.18 | 10 |
- 3:00 left: 37 trades, win 76%, P&L +1.22
- 2:00 left: 38 trades, win 95%, P&L +100.21

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 2 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.055, below 0 on 23/75
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

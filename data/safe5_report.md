# SAFE forward test (safe5)

Updated 2026-12-16 16:29 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 64/100 (no verdict) · research target 64/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 178 · settled: 178 · **trades at +10s: 64** · no trade (moved out of the 55-85c band or unconfirmed): 114
- Win rate **82.8%** vs break-even 75.6% (price paid + fee)
- **P&L after fees +70.34** at $10 a trade · per settled signal +0.40 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (37 blocks, used for the verdict): -0.24 to +2.44 · simple (diagnostic): -0.21 to +2.41
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +67.90

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 92/178 | 92 | +171.44 | 5 |
| +10s (primary) | 64/178 | 64 | +70.34 | 6 |
| +20s | 48/178 | 48 | -10.71 | 6 |
| +30s | 41/178 | 41 | -27.79 | 9 |
- 3:00 left: 32 trades, win 72%, P&L -12.05
- 2:00 left: 32 trades, win 94%, P&L +82.39

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 2 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.058, below 0 on 18/64
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

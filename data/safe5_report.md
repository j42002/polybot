# SAFE forward test (safe5)

Updated 2026-12-16 08:54 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 61/100 (no verdict) · research target 61/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 171 · settled: 171 · **trades at +10s: 61** · no trade (moved out of the 55-85c band or unconfirmed): 110
- Win rate **82.0%** vs break-even 75.9% (price paid + fee)
- **P&L after fees +57.13** at $10 a trade · per settled signal +0.33 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (35 blocks, used for the verdict): -0.45 to +2.32 · simple (diagnostic): -0.43 to +2.30
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +54.83

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 88/171 | 88 | +153.18 | 5 |
| +10s (primary) | 61/171 | 61 | +57.13 | 6 |
| +20s | 47/171 | 47 | -15.99 | 6 |
| +30s | 41/171 | 41 | -27.79 | 9 |
- 3:00 left: 31 trades, win 71%, P&L -15.15
- 2:00 left: 30 trades, win 93%, P&L +72.28

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.76s, max 1.43s
- Market lookup failed: 2 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.053, below 0 on 18/61
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

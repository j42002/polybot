# SAFE forward test (safe5)

Updated 2026-12-13 03:05 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 45/100 (no verdict) · research target 45/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 128 · settled: 128 · **trades at +10s: 45** · no trade (moved out of the 55-85c band or unconfirmed): 83
- Win rate **80.0%** vs break-even 75.5% (price paid + fee)
- **P&L after fees +33.08** at $10 a trade · per settled signal +0.26 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (27 blocks, used for the verdict): -0.76 to +2.23 · simple (diagnostic): -0.93 to +2.40
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +31.36

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 62/128 | 62 | +113.04 | 4 |
| +10s (primary) | 45/128 | 45 | +33.08 | 5 |
| +20s | 37/128 | 37 | -18.61 | 5 |
| +30s | 33/128 | 33 | -22.45 | 8 |
- 3:00 left: 28 trades, win 75%, P&L +0.70
- 2:00 left: 17 trades, win 88%, P&L +32.38

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.79s, max 1.43s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.052, below 0 on 13/45
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

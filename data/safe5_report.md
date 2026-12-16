# SAFE forward test (safe5)

Updated 2026-12-16 09:51 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 62/100 (no verdict) · research target 62/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 172 · settled: 172 · **trades at +10s: 62** · no trade (moved out of the 55-85c band or unconfirmed): 110
- Win rate **82.3%** vs break-even 75.7% (price paid + fee)
- **P&L after fees +62.41** at $10 a trade · per settled signal +0.36 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (36 blocks, used for the verdict): -0.36 to +2.38 · simple (diagnostic): -0.34 to +2.36
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +60.06

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 89/172 | 89 | +158.46 | 5 |
| +10s (primary) | 62/172 | 62 | +62.41 | 6 |
| +20s | 48/172 | 48 | -10.71 | 6 |
| +30s | 41/172 | 41 | -27.79 | 9 |
- 3:00 left: 31 trades, win 71%, P&L -15.15
- 2:00 left: 31 trades, win 94%, P&L +77.56

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.76s, max 1.43s
- Market lookup failed: 2 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.054, below 0 on 18/62
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

# SAFE forward test (safe5)

Updated 2026-12-25 05:28 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 124/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 308 · settled: 308 · **trades at +10s: 124** · no trade (moved out of the 55-85c band or unconfirmed): 184
- Win rate **85.5%** vs break-even 76.7% (price paid + fee)
- **P&L after fees +159.76** at $10 a trade · per settled signal +0.52 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (74 blocks, used for the verdict): +0.45 to +2.13 · simple (diagnostic): +0.42 to +2.16
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +155.22

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 172/308 | 172 | +308.08 | 7 |
| +10s (primary) | 124/308 | 124 | +159.76 | 8 |
| +20s | 91/308 | 91 | +2.51 | 10 |
| +30s | 82/308 | 82 | -15.92 | 13 |
- 3:00 left: 63 trades, win 79%, P&L +21.74
- 2:00 left: 61 trades, win 92%, P&L +138.02

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.75s, max 1.43s
- Market lookup failed: 4 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.052, below 0 on 43/124
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

# SAFE forward test (safe5)

Updated 2026-12-12 15:42 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 34/100 (no verdict) · research target 34/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 116 · settled: 116 · **trades at +10s: 34** · no trade (moved out of the 55-85c band or unconfirmed): 82
- Win rate **76.5%** vs break-even 75.2% (price paid + fee)
- **P&L after fees +12.26** at $10 a trade · per settled signal +0.11 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (24 blocks, used for the verdict): -1.43 to +2.15 · simple (diagnostic): -1.69 to +2.42
- Max drawdown -31.04 · fee 0.11 sensitivity (not judged): +10.95

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 51/116 | 51 | +90.28 | 4 |
| +10s (primary) | 34/116 | 34 | +12.26 | 5 |
| +20s | 26/116 | 26 | -35.77 | 5 |
| +30s | 24/116 | 24 | -43.35 | 8 |
- 3:00 left: 22 trades, win 73%, P&L -4.47
- 2:00 left: 12 trades, win 83%, P&L +16.73

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.79s, max 1.43s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.052, below 0 on 10/34
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

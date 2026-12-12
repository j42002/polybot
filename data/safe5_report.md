# SAFE forward test (safe5)

Updated 2026-12-12 13:48 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 33/100 (no verdict) · research target 33/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 114 · settled: 114 · **trades at +10s: 33** · no trade (moved out of the 55-85c band or unconfirmed): 81
- Win rate **75.8%** vs break-even 75.3% (price paid + fee)
- **P&L after fees +8.45** at $10 a trade · per settled signal +0.07 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (23 blocks, used for the verdict): -1.58 to +2.09 · simple (diagnostic): -1.85 to +2.36
- Max drawdown -31.04 · fee 0.11 sensitivity (not judged): +7.18

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 50/114 | 50 | +86.47 | 4 |
| +10s (primary) | 33/114 | 33 | +8.45 | 5 |
| +20s | 26/114 | 26 | -35.77 | 5 |
| +30s | 24/114 | 24 | -43.35 | 8 |
- 3:00 left: 22 trades, win 73%, P&L -4.47
- 2:00 left: 11 trades, win 82%, P&L +12.92

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.79s, max 1.43s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.052, below 0 on 10/33
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

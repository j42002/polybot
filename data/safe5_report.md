# SAFE forward test (safe5)

Updated 2026-12-25 23:33 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 131/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 321 · settled: 321 · **trades at +10s: 131** · no trade (moved out of the 55-85c band or unconfirmed): 190
- Win rate **85.5%** vs break-even 76.6% (price paid + fee)
- **P&L after fees +172.82** at $10 a trade · per settled signal +0.54 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (77 blocks, used for the verdict): +0.46 to +2.18 · simple (diagnostic): +0.47 to +2.17
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +167.99

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 181/321 | 181 | +327.73 | 7 |
| +10s (primary) | 131/321 | 131 | +172.82 | 8 |
| +20s | 96/321 | 96 | +3.35 | 10 |
| +30s | 86/321 | 86 | -19.28 | 13 |
- 3:00 left: 66 trades, win 79%, P&L +17.75
- 2:00 left: 65 trades, win 92%, P&L +155.07

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.75s, max 1.43s
- Market lookup failed: 4 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.053, below 0 on 45/131
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

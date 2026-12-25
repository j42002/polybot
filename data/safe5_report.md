# SAFE forward test (safe5)

Updated 2026-12-25 03:33 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 123/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 307 · settled: 307 · **trades at +10s: 123** · no trade (moved out of the 55-85c band or unconfirmed): 184
- Win rate **86.2%** vs break-even 76.7% (price paid + fee)
- **P&L after fees +170.02** at $10 a trade · per settled signal +0.55 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (73 blocks, used for the verdict): +0.55 to +2.21 · simple (diagnostic): +0.52 to +2.24
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +165.52

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 171/307 | 171 | +318.34 | 7 |
| +10s (primary) | 123/307 | 123 | +170.02 | 8 |
| +20s | 90/307 | 90 | +12.77 | 10 |
| +30s | 81/307 | 81 | -5.53 | 13 |
- 3:00 left: 63 trades, win 79%, P&L +21.74
- 2:00 left: 60 trades, win 93%, P&L +148.28

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.75s, max 1.43s
- Market lookup failed: 4 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.047, below 0 on 43/123
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

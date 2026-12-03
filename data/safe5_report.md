# SAFE forward test (safe5)

Updated 2026-12-03 00:16 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 0/100 (no verdict) · research target 0/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 3 · settled: 3 · **trades at +10s: 0** · no trade (moved out of the 55-85c band or unconfirmed): 3

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 3/3 | 3 | +14.61 | 0 |
| +10s (primary) | 0/3 | 0 | +0.00 | 0 |
| +20s | 0/3 | 0 | +0.00 | 0 |
| +30s | 0/3 | 0 | +0.00 | 0 |

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.61s, max 0.7s
- Market lookup failed: 0 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): n/a
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.

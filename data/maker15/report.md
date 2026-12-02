# Maker (limit-order) paper test, Kalshi BTC 15m

Generated 2026-12-02T00:50:03Z. Paper only, never trades. Rules frozen in data/maker15/PREREG.md.

**Verdict: FAILED.** First 100 fills: win 74.0% vs break-even 75.3% (-1.3 points, needed +3), P&L after fees -9.81.

Rule: post a buy limit 2c below the ask on the 12-minute AGREE side; it fills only if later trades print strictly through the limit with enough volume to cover the whole order; unfilled orders cancel at the close.

## Live forward test (judged)

- Orders posted 201 · **filled 132** (66% fill rate) · partial only 0 (not counted) · no signal 219 · no quote or data 102 · waiting 0
- Win rate **72.7%** vs break-even 74.6% (-1.9 points; needs +3)
- P&L after fees **-28.54** on 132 fills of $10 (maker fee as published for this series: quadratic). If a 0.0175 maker fee applied: -34.95
- Orders that never filled would have won 100% of 69. A big gap vs the filled win rate = fills come mostly when price runs against you.


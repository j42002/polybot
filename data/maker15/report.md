# Maker (limit-order) paper test, Kalshi BTC 15m

Generated 2026-11-29T05:13:17Z. Paper only, never trades. Rules frozen in data/maker15/PREREG.md.

**Verdict: PENDING. 78/100 filled trades, 22 to go.**

Rule: post a buy limit 2c below the ask on the 12-minute AGREE side; it fills only if later trades print strictly through the limit with enough volume to cover the whole order; unfilled orders cancel at the close.

## Live forward test (judged)

- Orders posted 119 · **filled 78** (66% fill rate) · partial only 0 (not counted) · no signal 110 · no quote or data 22 · waiting 1
- Win rate **70.5%** vs break-even 73.7% (-3.2 points; needs +3)
- P&L after fees **-30.43** on 78 fills of $10 (maker fee as published for this series: quadratic). If a 0.0175 maker fee applied: -34.31
- Orders that never filled would have won 100% of 41. A big gap vs the filled win rate = fills come mostly when price runs against you.


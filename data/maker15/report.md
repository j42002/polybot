# Maker (limit-order) paper test, Kalshi BTC 15m

Generated 2026-11-29T08:00:34Z. Paper only, never trades. Rules frozen in data/maker15/PREREG.md.

**Verdict: PENDING. 81/100 filled trades, 19 to go.**

Rule: post a buy limit 2c below the ask on the 12-minute AGREE side; it fills only if later trades print strictly through the limit with enough volume to cover the whole order; unfilled orders cancel at the close.

## Live forward test (judged)

- Orders posted 125 · **filled 81** (65% fill rate) · partial only 0 (not counted) · no signal 114 · no quote or data 24 · waiting 0
- Win rate **70.4%** vs break-even 74.3% (-4.0 points; needs +3)
- P&L after fees **-37.07** on 81 fills of $10 (maker fee as published for this series: quadratic). If a 0.0175 maker fee applied: -41.02
- Orders that never filled would have won 100% of 44. A big gap vs the filled win rate = fills come mostly when price runs against you.


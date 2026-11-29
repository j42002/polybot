# Maker (limit-order) paper test, Kalshi BTC 15m

Generated 2026-11-29T08:56:06Z. Paper only, never trades. Rules frozen in data/maker15/PREREG.md.

**Verdict: PENDING. 82/100 filled trades, 18 to go.**

Rule: post a buy limit 2c below the ask on the 12-minute AGREE side; it fills only if later trades print strictly through the limit with enough volume to cover the whole order; unfilled orders cancel at the close.

## Live forward test (judged)

- Orders posted 127 · **filled 82** (65% fill rate) · partial only 0 (not counted) · no signal 115 · no quote or data 24 · waiting 0
- Win rate **70.7%** vs break-even 74.5% (-3.7 points; needs +3)
- P&L after fees **-35.53** on 82 fills of $10 (maker fee as published for this series: quadratic). If a 0.0175 maker fee applied: -39.51
- Orders that never filled would have won 100% of 45. A big gap vs the filled win rate = fills come mostly when price runs against you.


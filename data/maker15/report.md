# Maker (limit-order) paper test, Kalshi BTC 15m

Generated 2026-11-29T09:51:37Z. Paper only, never trades. Rules frozen in data/maker15/PREREG.md.

**Verdict: PENDING. 84/100 filled trades, 16 to go.**

Rule: post a buy limit 2c below the ask on the 12-minute AGREE side; it fills only if later trades print strictly through the limit with enough volume to cover the whole order; unfilled orders cancel at the close.

## Live forward test (judged)

- Orders posted 129 · **filled 84** (65% fill rate) · partial only 0 (not counted) · no signal 117 · no quote or data 24 · waiting 0
- Win rate **71.4%** vs break-even 74.4% (-2.9 points; needs +3)
- P&L after fees **-26.86** on 84 fills of $10 (maker fee as published for this series: quadratic). If a 0.0175 maker fee applied: -30.96
- Orders that never filled would have won 100% of 45. A big gap vs the filled win rate = fills come mostly when price runs against you.


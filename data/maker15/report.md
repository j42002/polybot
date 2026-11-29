# Maker (limit-order) paper test, Kalshi BTC 15m

Generated 2026-11-29T06:09:09Z. Paper only, never trades. Rules frozen in data/maker15/PREREG.md.

**Verdict: PENDING. 79/100 filled trades, 21 to go.**

Rule: post a buy limit 2c below the ask on the 12-minute AGREE side; it fills only if later trades print strictly through the limit with enough volume to cover the whole order; unfilled orders cancel at the close.

## Live forward test (judged)

- Orders posted 121 · **filled 79** (65% fill rate) · partial only 0 (not counted) · no signal 112 · no quote or data 22 · waiting 0
- Win rate **69.6%** vs break-even 74.0% (-4.4 points; needs +3)
- P&L after fees **-39.73** on 79 fills of $10 (maker fee as published for this series: quadratic). If a 0.0175 maker fee applied: -43.63
- Orders that never filled would have won 100% of 42. A big gap vs the filled win rate = fills come mostly when price runs against you.


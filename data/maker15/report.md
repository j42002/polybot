# Maker (limit-order) paper test, Kalshi BTC 15m

Generated 2026-11-28T22:43:43Z. Paper only, never trades. Rules frozen in data/maker15/PREREG.md.

**Verdict: PENDING. 69/100 filled trades, 31 to go.**

Rule: post a buy limit 2c below the ask on the 12-minute AGREE side; it fills only if later trades print strictly through the limit with enough volume to cover the whole order; unfilled orders cancel at the close.

## Live forward test (judged)

- Orders posted 104 · **filled 69** (66% fill rate) · partial only 0 (not counted) · no signal 102 · no quote or data 20 · waiting 0
- Win rate **73.9%** vs break-even 74.4% (-0.5 points; needs +3)
- P&L after fees **+3.17** on 69 fills of $10 (maker fee as published for this series: quadratic). If a 0.0175 maker fee applied: -0.17
- Orders that never filled would have won 100% of 35. A big gap vs the filled win rate = fills come mostly when price runs against you.


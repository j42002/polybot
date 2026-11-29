# Maker (limit-order) paper test, Kalshi BTC 15m

Generated 2026-11-29T01:30:48Z. Paper only, never trades. Rules frozen in data/maker15/PREREG.md.

**Verdict: PENDING. 72/100 filled trades, 28 to go.**

Rule: post a buy limit 2c below the ask on the 12-minute AGREE side; it fills only if later trades print strictly through the limit with enough volume to cover the whole order; unfilled orders cancel at the close.

## Live forward test (judged)

- Orders posted 112 · **filled 72** (64% fill rate) · partial only 0 (not counted) · no signal 104 · no quote or data 21 · waiting 0
- Win rate **73.6%** vs break-even 73.8% (-0.1 points; needs +3)
- P&L after fees **+4.64** on 72 fills of $10 (maker fee as published for this series: quadratic). If a 0.0175 maker fee applied: +1.07
- Orders that never filled would have won 100% of 40. A big gap vs the filled win rate = fills come mostly when price runs against you.


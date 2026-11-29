# Maker (limit-order) paper test, Kalshi BTC 15m

Generated 2026-11-29T00:34:46Z. Paper only, never trades. Rules frozen in data/maker15/PREREG.md.

**Verdict: PENDING. 71/100 filled trades, 29 to go.**

Rule: post a buy limit 2c below the ask on the 12-minute AGREE side; it fills only if later trades print strictly through the limit with enough volume to cover the whole order; unfilled orders cancel at the close.

## Live forward test (judged)

- Orders posted 109 · **filled 71** (65% fill rate) · partial only 0 (not counted) · no signal 103 · no quote or data 21 · waiting 0
- Win rate **73.2%** vs break-even 73.9% (-0.7 points; needs +3)
- P&L after fees **-1.60** on 71 fills of $10 (maker fee as published for this series: quadratic). If a 0.0175 maker fee applied: -5.10
- Orders that never filled would have won 100% of 38. A big gap vs the filled win rate = fills come mostly when price runs against you.


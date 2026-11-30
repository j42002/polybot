# Maker (limit-order) paper test, Kalshi BTC 15m

Generated 2026-11-30T00:39:34Z. Paper only, never trades. Rules frozen in data/maker15/PREREG.md.

**Verdict: PENDING. 96/100 filled trades, 4 to go.**

Rule: post a buy limit 2c below the ask on the 12-minute AGREE side; it fills only if later trades print strictly through the limit with enough volume to cover the whole order; unfilled orders cancel at the close.

## Live forward test (judged)

- Orders posted 149 · **filled 96** (64% fill rate) · partial only 0 (not counted) · no signal 150 · no quote or data 30 · waiting 0
- Win rate **72.9%** vs break-even 75.0% (-2.1 points; needs +3)
- P&L after fees **-18.29** on 96 fills of $10 (maker fee as published for this series: quadratic). If a 0.0175 maker fee applied: -22.91
- Orders that never filled would have won 100% of 53. A big gap vs the filled win rate = fills come mostly when price runs against you.


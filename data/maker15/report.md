# Maker (limit-order) paper test, Kalshi BTC 15m

Generated 2026-11-29T21:53:08Z. Paper only, never trades. Rules frozen in data/maker15/PREREG.md.

**Verdict: PENDING. 95/100 filled trades, 5 to go.**

Rule: post a buy limit 2c below the ask on the 12-minute AGREE side; it fills only if later trades print strictly through the limit with enough volume to cover the whole order; unfilled orders cancel at the close.

## Live forward test (judged)

- Orders posted 147 · **filled 95** (65% fill rate) · partial only 0 (not counted) · no signal 143 · no quote or data 28 · waiting 0
- Win rate **72.6%** vs break-even 74.8% (-2.1 points; needs +3)
- P&L after fees **-18.79** on 95 fills of $10 (maker fee as published for this series: quadratic). If a 0.0175 maker fee applied: -23.40
- Orders that never filled would have won 100% of 52. A big gap vs the filled win rate = fills come mostly when price runs against you.


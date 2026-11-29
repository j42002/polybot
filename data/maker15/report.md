# Maker (limit-order) paper test, Kalshi BTC 15m

Generated 2026-11-29T18:11:03Z. Paper only, never trades. Rules frozen in data/maker15/PREREG.md.

**Verdict: PENDING. 93/100 filled trades, 7 to go.**

Rule: post a buy limit 2c below the ask on the 12-minute AGREE side; it fills only if later trades print strictly through the limit with enough volume to cover the whole order; unfilled orders cancel at the close.

## Live forward test (judged)

- Orders posted 143 · **filled 93** (65% fill rate) · partial only 0 (not counted) · no signal 132 · no quote or data 28 · waiting 0
- Win rate **73.1%** vs break-even 74.6% (-1.5 points; needs +3)
- P&L after fees **-10.60** on 93 fills of $10 (maker fee as published for this series: quadratic). If a 0.0175 maker fee applied: -15.14
- Orders that never filled would have won 100% of 50. A big gap vs the filled win rate = fills come mostly when price runs against you.


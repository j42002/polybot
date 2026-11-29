# Maker (limit-order) paper test, Kalshi BTC 15m

Generated 2026-11-29T10:47:11Z. Paper only, never trades. Rules frozen in data/maker15/PREREG.md.

**Verdict: PENDING. 87/100 filled trades, 13 to go.**

Rule: post a buy limit 2c below the ask on the 12-minute AGREE side; it fills only if later trades print strictly through the limit with enough volume to cover the whole order; unfilled orders cancel at the close.

## Live forward test (judged)

- Orders posted 132 · **filled 87** (66% fill rate) · partial only 0 (not counted) · no signal 117 · no quote or data 25 · waiting 0
- Win rate **71.3%** vs break-even 74.1% (-2.8 points; needs +3)
- P&L after fees **-25.18** on 87 fills of $10 (maker fee as published for this series: quadratic). If a 0.0175 maker fee applied: -29.48
- Orders that never filled would have won 100% of 45. A big gap vs the filled win rate = fills come mostly when price runs against you.


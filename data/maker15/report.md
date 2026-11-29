# Maker (limit-order) paper test, Kalshi BTC 15m

Generated 2026-11-29T20:02:03Z. Paper only, never trades. Rules frozen in data/maker15/PREREG.md.

**Verdict: PENDING. 94/100 filled trades, 6 to go.**

Rule: post a buy limit 2c below the ask on the 12-minute AGREE side; it fills only if later trades print strictly through the limit with enough volume to cover the whole order; unfilled orders cancel at the close.

## Live forward test (judged)

- Orders posted 145 · **filled 94** (65% fill rate) · partial only 0 (not counted) · no signal 138 · no quote or data 28 · waiting 0
- Win rate **73.4%** vs break-even 74.7% (-1.3 points; needs +3)
- P&L after fees **-8.95** on 94 fills of $10 (maker fee as published for this series: quadratic). If a 0.0175 maker fee applied: -13.52
- Orders that never filled would have won 100% of 51. A big gap vs the filled win rate = fills come mostly when price runs against you.


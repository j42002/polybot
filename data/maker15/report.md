# Maker (limit-order) paper test, Kalshi BTC 15m

Generated 2026-11-29T12:38:03Z. Paper only, never trades. Rules frozen in data/maker15/PREREG.md.

**Verdict: PENDING. 88/100 filled trades, 12 to go.**

Rule: post a buy limit 2c below the ask on the 12-minute AGREE side; it fills only if later trades print strictly through the limit with enough volume to cover the whole order; unfilled orders cancel at the close.

## Live forward test (judged)

- Orders posted 134 · **filled 88** (66% fill rate) · partial only 0 (not counted) · no signal 121 · no quote or data 26 · waiting 0
- Win rate **71.6%** vs break-even 73.9% (-2.3 points; needs +3)
- P&L after fees **-18.04** on 88 fills of $10 (maker fee as published for this series: quadratic). If a 0.0175 maker fee applied: -22.42
- Orders that never filled would have won 100% of 46. A big gap vs the filled win rate = fills come mostly when price runs against you.


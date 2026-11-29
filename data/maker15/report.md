# Maker (limit-order) paper test, Kalshi BTC 15m

Generated 2026-11-29T14:29:02Z. Paper only, never trades. Rules frozen in data/maker15/PREREG.md.

**Verdict: PENDING. 89/100 filled trades, 11 to go.**

Rule: post a buy limit 2c below the ask on the 12-minute AGREE side; it fills only if later trades print strictly through the limit with enough volume to cover the whole order; unfilled orders cancel at the close.

## Live forward test (judged)

- Orders posted 137 · **filled 89** (65% fill rate) · partial only 0 (not counted) · no signal 126 · no quote or data 26 · waiting 0
- Win rate **71.9%** vs break-even 74.0% (-2.1 points; needs +3)
- P&L after fees **-15.88** on 89 fills of $10 (maker fee as published for this series: quadratic). If a 0.0175 maker fee applied: -20.30
- Orders that never filled would have won 100% of 48. A big gap vs the filled win rate = fills come mostly when price runs against you.


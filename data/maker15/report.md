# Maker (limit-order) paper test, Kalshi BTC 15m

Generated 2026-11-30T03:26:05Z. Paper only, never trades. Rules frozen in data/maker15/PREREG.md.

**Verdict: PENDING. 98/100 filled trades, 2 to go.**

Rule: post a buy limit 2c below the ask on the 12-minute AGREE side; it fills only if later trades print strictly through the limit with enough volume to cover the whole order; unfilled orders cancel at the close.

## Live forward test (judged)

- Orders posted 151 · **filled 98** (65% fill rate) · partial only 0 (not counted) · no signal 159 · no quote or data 30 · waiting 0
- Win rate **73.5%** vs break-even 75.2% (-1.7 points; needs +3)
- P&L after fees **-14.25** on 98 fills of $10 (maker fee as published for this series: quadratic). If a 0.0175 maker fee applied: -18.93
- Orders that never filled would have won 100% of 53. A big gap vs the filled win rate = fills come mostly when price runs against you.


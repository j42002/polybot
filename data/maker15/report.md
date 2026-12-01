# Maker (limit-order) paper test, Kalshi BTC 15m

Generated 2026-12-01T20:12:07Z. Paper only, never trades. Rules frozen in data/maker15/PREREG.md.

**Verdict: FAILED.** First 100 fills: win 74.0% vs break-even 75.3% (-1.3 points, needed +3), P&L after fees -9.81.

Rule: post a buy limit 2c below the ask on the 12-minute AGREE side; it fills only if later trades print strictly through the limit with enough volume to cover the whole order; unfilled orders cancel at the close.

## Live forward test (judged)

- Orders posted 193 · **filled 127** (66% fill rate) · partial only 0 (not counted) · no signal 210 · no quote or data 100 · waiting 0
- Win rate **72.4%** vs break-even 74.7% (-2.3 points; needs +3)
- P&L after fees **-28.41** on 127 fills of $10 (maker fee as published for this series: quadratic). If a 0.0175 maker fee applied: -34.56
- Orders that never filled would have won 100% of 66. A big gap vs the filled win rate = fills come mostly when price runs against you.


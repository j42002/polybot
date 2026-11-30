# Maker (limit-order) paper test, Kalshi BTC 15m

Generated 2026-11-30T12:41:33Z. Paper only, never trades. Rules frozen in data/maker15/PREREG.md.

**Verdict: FAILED.** First 100 fills: win 74.0% vs break-even 75.3% (-1.3 points, needed +3), P&L after fees -9.81.

Rule: post a buy limit 2c below the ask on the 12-minute AGREE side; it fills only if later trades print strictly through the limit with enough volume to cover the whole order; unfilled orders cancel at the close.

## Live forward test (judged)

- Orders posted 167 · **filled 109** (65% fill rate) · partial only 0 (not counted) · no signal 173 · no quote or data 37 · waiting 0
- Win rate **74.3%** vs break-even 75.3% (-1.0 points; needs +3)
- P&L after fees **-11.62** on 109 fills of $10 (maker fee as published for this series: quadratic). If a 0.0175 maker fee applied: -16.77
- Orders that never filled would have won 100% of 58. A big gap vs the filled win rate = fills come mostly when price runs against you.


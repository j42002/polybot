# Maker (limit-order) paper test, Kalshi BTC 15m

Generated 2026-12-01T12:46:40Z. Paper only, never trades. Rules frozen in data/maker15/PREREG.md.

**Verdict: FAILED.** First 100 fills: win 74.0% vs break-even 75.3% (-1.3 points, needed +3), P&L after fees -9.81.

Rule: post a buy limit 2c below the ask on the 12-minute AGREE side; it fills only if later trades print strictly through the limit with enough volume to cover the whole order; unfilled orders cancel at the close.

## Live forward test (judged)

- Orders posted 184 · **filled 121** (66% fill rate) · partial only 0 (not counted) · no signal 195 · no quote or data 95 · waiting 0
- Win rate **73.6%** vs break-even 75.4% (-1.9 points; needs +3)
- P&L after fees **-21.32** on 121 fills of $10 (maker fee as published for this series: quadratic). If a 0.0175 maker fee applied: -27.03
- Orders that never filled would have won 100% of 63. A big gap vs the filled win rate = fills come mostly when price runs against you.


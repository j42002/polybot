# Maker (limit-order) paper test, Kalshi BTC 15m

Generated 2026-11-28T21:48:05Z. Paper only, never trades. Rules frozen in data/maker15/PREREG.md.

**Verdict: PENDING. 68/100 filled trades, 32 to go.**

Rule: post a buy limit 2c below the ask on the 12-minute AGREE side; it fills only if later trades print strictly through the limit with enough volume to cover the whole order; unfilled orders cancel at the close.

## Live forward test (judged)

- Orders posted 102 · **filled 68** (67% fill rate) · partial only 0 (not counted) · no signal 101 · no quote or data 19 · waiting 0
- Win rate **75.0%** vs break-even 74.6% (+0.4 points; needs +3)
- P&L after fees **+13.09** on 68 fills of $10 (maker fee as published for this series: quadratic). If a 0.0175 maker fee applied: +9.82
- Orders that never filled would have won 100% of 34. A big gap vs the filled win rate = fills come mostly when price runs against you.


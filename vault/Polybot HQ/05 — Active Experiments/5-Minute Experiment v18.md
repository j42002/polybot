---
polybot_auto: true
updated: 2026-12-01 12:06 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **94 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-01 12:06 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1621 settled rounds observed · 284 alerts (278 delivered) · **94 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 60/1579 valid rounds (3.8%) where Coinbase points at the wrong winner · missing 90
2. **Model vs market accuracy (Brier, lower is better):** model 0.1579 vs market 0.1601 on 1621 rounds -> model sharper
3. **Simulated profit after fees:** -109.39 on 94 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -3.51 to +1.18
4. **Quote available at simulated tap (size not verified):** 5s 142/278 · 10s 136/278 · 20s 122/278 · 30s 94/278
5. **Max drawdown:** -157.53
6. **Loop health and missing data:** 152 runs, stalls over 5s 20/250739 loops, longest BTC price gap 21.8s · checks with no market quote 180/7936 (book fallback used 3248) · bad close samples 36 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 94/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 94/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 162/278 delivered alerts (58%) vs average break-even 51% at the alert price.
- Same 94 tickets at every delay (right 40/94): 5s -128.45 · 10s -130.46 · 20s -122.58 · 30s -109.39. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 48, of which right 29/48. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

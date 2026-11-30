---
polybot_auto: true
updated: 2026-11-30 14:25 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **85 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-11-30 13:58 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1367 settled rounds observed · 250 alerts (245 delivered) · **85 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 55/1335 valid rounds (4.1%) where Coinbase points at the wrong winner · missing 72
2. **Model vs market accuracy (Brier, lower is better):** model 0.1575 vs market 0.1599 on 1367 rounds -> model sharper
3. **Simulated profit after fees:** -91.90 on 85 trades of $10 · win rate 44% vs break-even 46%, 95% range per trade -3.53 to +1.37
4. **Quote available at simulated tap (size not verified):** 5s 121/245 · 10s 118/245 · 20s 107/245 · 30s 85/245
5. **Max drawdown:** -140.03
6. **Loop health and missing data:** 128 runs, stalls over 5s 19/211146 loops, longest BTC price gap 21.8s · checks with no market quote 163/6692 (book fallback used 2720) · bad close samples 30 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 85/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 85/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 144/245 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 85 tickets at every delay (right 37/85): 5s -115.01 · 10s -117.02 · 20s -105.90 · 30s -91.90. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 36, of which right 24/36. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

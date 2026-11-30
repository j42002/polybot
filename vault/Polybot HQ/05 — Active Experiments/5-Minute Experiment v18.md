---
polybot_auto: true
updated: 2026-11-30 09:45 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **79 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-11-30 09:21 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1311 settled rounds observed · 237 alerts (232 delivered) · **79 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 54/1279 valid rounds (4.2%) where Coinbase points at the wrong winner · missing 73
2. **Model vs market accuracy (Brier, lower is better):** model 0.1579 vs market 0.1600 on 1311 rounds -> model sharper
3. **Simulated profit after fees:** -86.38 on 79 trades of $10 · win rate 43% vs break-even 46%, 95% range per trade -3.66 to +1.47
4. **Quote available at simulated tap (size not verified):** 5s 112/232 · 10s 109/232 · 20s 99/232 · 30s 79/232
5. **Max drawdown:** -137.78
6. **Loop health and missing data:** 123 runs, stalls over 5s 19/202897 loops, longest BTC price gap 21.8s · checks with no market quote 158/6425 (book fallback used 2590) · bad close samples 30 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 79/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 79/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 136/232 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 79 tickets at every delay (right 34/79): 5s -110.92 · 10s -112.97 · 20s -101.85 · 30s -86.38. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 33, of which right 23/33. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

---
polybot_auto: true
updated: 2026-11-30 17:15 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **86 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-11-30 16:44 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1399 settled rounds observed · 256 alerts (251 delivered) · **86 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 56/1364 valid rounds (4.1%) where Coinbase points at the wrong winner · missing 76
2. **Model vs market accuracy (Brier, lower is better):** model 0.1575 vs market 0.1599 on 1399 rounds -> model sharper
3. **Simulated profit after fees:** -77.47 on 86 trades of $10 · win rate 44% vs break-even 46%, 95% range per trade -3.35 to +1.54
4. **Quote available at simulated tap (size not verified):** 5s 126/251 · 10s 122/251 · 20s 110/251 · 30s 86/251
5. **Max drawdown:** -140.03
6. **Loop health and missing data:** 131 runs, stalls over 5s 19/216096 loops, longest BTC price gap 21.8s · checks with no market quote 165/6850 (book fallback used 2768) · bad close samples 33 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 86/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 86/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 146/251 delivered alerts (58%) vs average break-even 51% at the alert price.
- Same 86 tickets at every delay (right 38/86): 5s -99.28 · 10s -101.29 · 20s -90.17 · 30s -77.47. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 40, of which right 25/40. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

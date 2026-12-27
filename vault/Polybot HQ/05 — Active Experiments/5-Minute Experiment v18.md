---
polybot_auto: true
updated: 2026-12-27 03:10 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **281 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-27 03:09 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8346 settled rounds observed · 1124 alerts (1096 delivered) · **281 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 166/7968 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 822
2. **Model vs market accuracy (Brier, lower is better):** model 0.1540 vs market 0.1576 on 8346 rounds -> model sharper
3. **Simulated profit after fees:** -279.62 on 281 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.39 to +0.40
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 281 trades at the live 0.11 coefficient -303.48 · zero fee -128.76. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 552/1096 · 10s 482/1096 · 20s 383/1096 · 30s 281/1096
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 800 runs, stalls over 5s 84/1319762 loops, longest BTC price gap 1162.7s · checks with no market quote 3777/41033 (book fallback used 14022) · bad close samples 179 · undelivered alerts 28 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 281/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 281/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 673/1095 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 281 tickets at every delay (right 118/281): 5s -378.54 · 10s -384.92 · 20s -367.39 · 30s -279.62. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 271, of which right 184/271. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

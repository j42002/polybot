---
polybot_auto: true
updated: 2026-12-24 10:26 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **259 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-24 10:25 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7625 settled rounds observed · 1028 alerts (1006 delivered) · **259 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 153/7281 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 762
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1573 on 7625 rounds -> model sharper
3. **Simulated profit after fees:** -329.59 on 259 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.72 to +0.17
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 259 trades at the live 0.11 coefficient -351.76 · zero fee -189.38. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 497/1006 · 10s 432/1006 · 20s 356/1006 · 30s 259/1006
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 732 runs, stalls over 5s 72/1207594 loops, longest BTC price gap 1162.7s · checks with no market quote 3226/37488 (book fallback used 12900) · bad close samples 167 · undelivered alerts 22 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 259/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 259/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 613/1005 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 259 tickets at every delay (right 106/259): 5s -424.43 · 10s -430.83 · 20s -417.54 · 30s -329.59. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 238, of which right 161/238. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

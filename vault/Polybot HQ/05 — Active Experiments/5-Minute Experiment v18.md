---
polybot_auto: true
updated: 2026-12-18 05:31 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **213 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-18 05:30 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6021 settled rounds observed · 826 alerts (810 delivered) · **213 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 126/5750 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 579
2. **Model vs market accuracy (Brier, lower is better):** model 0.1545 vs market 0.1583 on 6021 rounds -> model sharper
3. **Simulated profit after fees:** -177.00 on 213 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.42 to +0.76
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 213 trades at the live 0.11 coefficient -195.34 · zero fee -60.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 405/810 · 10s 365/810 · 20s 307/810 · 30s 213/810
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 576 runs, stalls over 5s 54/950250 loops, longest BTC price gap 21.8s · checks with no market quote 1563/29559 (book fallback used 10933) · bad close samples 121 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 213/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 213/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 497/808 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 213 tickets at every delay (right 92/213): 5s -246.42 · 10s -252.59 · 20s -246.13 · 30s -177.00. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 192, of which right 134/192. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

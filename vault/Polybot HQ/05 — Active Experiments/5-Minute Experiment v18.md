---
polybot_auto: true
updated: 2026-12-06 18:03 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **122 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-06 17:25 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3017 settled rounds observed · 465 alerts (458 delivered) · **122 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 83/2911 valid rounds (2.9%) where Coinbase points at the wrong winner · missing 218
2. **Model vs market accuracy (Brier, lower is better):** model 0.1552 vs market 0.1587 on 3017 rounds -> model sharper
3. **Simulated profit after fees:** -163.64 on 122 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.39 to +0.70
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 122 trades at the live 0.11 coefficient -174.04 · zero fee -97.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 209/458 · 10s 196/458 · 20s 167/458 · 30s 122/458
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 285 runs, stalls over 5s 23/470177 loops, longest BTC price gap 21.8s · checks with no market quote 453/14788 (book fallback used 5869) · bad close samples 60 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 122/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 122/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 273/457 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 122 tickets at every delay (right 51/122): 5s -179.69 · 10s -184.89 · 20s -169.64 · 30s -163.64. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 87, of which right 60/87. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

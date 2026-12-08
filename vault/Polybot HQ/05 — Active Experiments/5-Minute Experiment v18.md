---
polybot_auto: true
updated: 2026-12-08 14:57 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **139 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-08 14:57 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3530 settled rounds observed · 529 alerts (522 delivered) · **139 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 90/3372 valid rounds (2.7%) where Coinbase points at the wrong winner · missing 285
2. **Model vs market accuracy (Brier, lower is better):** model 0.1543 vs market 0.1581 on 3530 rounds -> model sharper
3. **Simulated profit after fees:** -163.20 on 139 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.13 to +0.78
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 139 trades at the live 0.11 coefficient -175.14 · zero fee -87.65. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 240/522 · 10s 225/522 · 20s 190/522 · 30s 139/522
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 333 runs, stalls over 5s 28/549369 loops, longest BTC price gap 21.8s · checks with no market quote 531/17291 (book fallback used 6632) · bad close samples 71 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 139/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 139/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 315/521 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 139 tickets at every delay (right 58/139): 5s -197.49 · 10s -202.55 · 20s -187.25 · 30s -163.20. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 101, of which right 71/101. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

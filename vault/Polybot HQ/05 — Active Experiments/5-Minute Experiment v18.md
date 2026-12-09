---
polybot_auto: true
updated: 2026-12-09 18:14 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **148 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-09 17:31 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3828 settled rounds observed · 574 alerts (566 delivered) · **148 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 93/3657 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 308
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1583 on 3828 rounds -> model sharper
3. **Simulated profit after fees:** -164.47 on 148 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.01 to +0.79
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 148 trades at the live 0.11 coefficient -177.19 · zero fee -84.07. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 259/566 · 10s 240/566 · 20s 203/566 · 30s 148/566
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 361 runs, stalls over 5s 33/595558 loops, longest BTC price gap 21.8s · checks with no market quote 587/18752 (book fallback used 7204) · bad close samples 76 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 148/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 148/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 343/564 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 148 tickets at every delay (right 62/148): 5s -200.58 · 10s -208.21 · 20s -194.07 · 30s -164.47. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 111, of which right 77/111. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

---
polybot_auto: true
updated: 2026-12-08 01:29 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **130 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-08 00:43 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3371 settled rounds observed · 512 alerts (505 delivered) · **130 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 89/3220 valid rounds (2.8%) where Coinbase points at the wrong winner · missing 272
2. **Model vs market accuracy (Brier, lower is better):** model 0.1546 vs market 0.1584 on 3371 rounds -> model sharper
3. **Simulated profit after fees:** -177.29 on 130 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.35 to +0.62
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 130 trades at the live 0.11 coefficient -188.40 · zero fee -107.00. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 229/505 · 10s 214/505 · 20s 180/505 · 30s 130/505
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 318 runs, stalls over 5s 24/524626 loops, longest BTC price gap 21.8s · checks with no market quote 495/16508 (book fallback used 6317) · bad close samples 69 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 130/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 130/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 305/504 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 130 tickets at every delay (right 54/130): 5s -196.45 · 10s -201.65 · 20s -186.35 · 30s -177.29. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 99, of which right 70/99. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

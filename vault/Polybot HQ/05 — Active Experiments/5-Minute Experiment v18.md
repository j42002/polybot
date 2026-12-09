---
polybot_auto: true
updated: 2026-12-09 00:27 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **142 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-09 00:26 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3636 settled rounds observed · 538 alerts (531 delivered) · **142 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 91/3474 valid rounds (2.6%) where Coinbase points at the wrong winner · missing 293
2. **Model vs market accuracy (Brier, lower is better):** model 0.1545 vs market 0.1581 on 3636 rounds -> model sharper
3. **Simulated profit after fees:** -174.81 on 142 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.16 to +0.70
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 142 trades at the live 0.11 coefficient -187.01 · zero fee -97.65. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 248/531 · 10s 232/531 · 20s 196/531 · 30s 142/531
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 343 runs, stalls over 5s 32/565862 loops, longest BTC price gap 21.8s · checks with no market quote 557/17812 (book fallback used 6816) · bad close samples 73 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 142/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 142/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 320/530 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 142 tickets at every delay (right 59/142): 5s -207.87 · 10s -212.93 · 20s -198.87 · 30s -174.81. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 106, of which right 75/106. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

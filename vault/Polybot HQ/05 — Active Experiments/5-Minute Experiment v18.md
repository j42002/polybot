---
polybot_auto: true
updated: 2026-12-16 07:34 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **199 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-16 07:00 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5532 settled rounds observed · 779 alerts (763 delivered) · **199 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 120/5285 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 506
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1582 on 5532 rounds -> model sharper
3. **Simulated profit after fees:** -141.12 on 199 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.34 to +0.92
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 199 trades at the live 0.11 coefficient -158.18 · zero fee -33.14. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 374/763 · 10s 342/763 · 20s 291/763 · 30s 199/763
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 527 runs, stalls over 5s 53/869401 loops, longest BTC price gap 21.8s · checks with no market quote 1198/27162 (book fallback used 10296) · bad close samples 111 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 199/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 199/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 469/762 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 199 tickets at every delay (right 88/199): 5s -197.34 · 10s -203.53 · 20s -197.12 · 30s -141.12. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 175, of which right 122/175. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

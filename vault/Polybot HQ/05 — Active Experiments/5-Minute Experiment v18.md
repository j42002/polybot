---
polybot_auto: true
updated: 2026-12-22 10:45 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **246 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-22 09:54 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7112 settled rounds observed · 957 alerts (938 delivered) · **246 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 146/6788 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 694
2. **Model vs market accuracy (Brier, lower is better):** model 0.1539 vs market 0.1577 on 7112 rounds -> model sharper
3. **Simulated profit after fees:** -294.81 on 246 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.68 to +0.28
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 246 trades at the live 0.11 coefficient -315.87 · zero fee -161.52. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 466/938 · 10s 408/938 · 20s 342/938 · 30s 246/938
5. **Max drawdown:** -342.94
6. **Loop health and missing data:** 681 runs, stalls over 5s 66/1123463 loops, longest BTC price gap 1162.7s · checks with no market quote 2730/34940 (book fallback used 12078) · bad close samples 156 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 246/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 246/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 574/937 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 246 tickets at every delay (right 102/246): 5s -389.78 · 10s -396.64 · 20s -382.76 · 30s -294.81. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 220, of which right 149/220. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

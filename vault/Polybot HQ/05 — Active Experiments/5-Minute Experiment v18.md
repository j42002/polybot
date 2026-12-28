---
polybot_auto: true
updated: 2026-12-28 20:07 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **287 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-28 20:06 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8784 settled rounds observed · 1150 alerts (1122 delivered) · **287 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 174/8389 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 872
2. **Model vs market accuracy (Brier, lower is better):** model 0.1538 vs market 0.1574 on 8784 rounds -> model sharper
3. **Simulated profit after fees:** -319.55 on 287 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.49 to +0.27
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 287 trades at the live 0.11 coefficient -344.01 · zero fee -164.95. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 571/1122 · 10s 499/1122 · 20s 391/1122 · 30s 287/1122
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 843 runs, stalls over 5s 86/1390706 loops, longest BTC price gap 1162.7s · checks with no market quote 4611/43226 (book fallback used 14218) · bad close samples 187 · undelivered alerts 28 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 287/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 287/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 688/1121 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 287 tickets at every delay (right 119/287): 5s -417.92 · 10s -424.54 · 20s -407.21 · 30s -319.55. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 284, of which right 194/284. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

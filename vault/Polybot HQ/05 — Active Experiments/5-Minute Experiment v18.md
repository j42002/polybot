---
polybot_auto: true
updated: 2026-12-07 00:28 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **123 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-07 00:03 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3091 settled rounds observed · 476 alerts (469 delivered) · **123 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 84/2968 valid rounds (2.8%) where Coinbase points at the wrong winner · missing 238
2. **Model vs market accuracy (Brier, lower is better):** model 0.1551 vs market 0.1588 on 3091 rounds -> model sharper
3. **Simulated profit after fees:** -174.30 on 123 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.45 to +0.62
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 123 trades at the live 0.11 coefficient -184.81 · zero fee -107.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 213/469 · 10s 200/469 · 20s 170/469 · 30s 123/469
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 292 runs, stalls over 5s 23/481727 loops, longest BTC price gap 21.8s · checks with no market quote 476/15152 (book fallback used 5965) · bad close samples 61 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 123/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 123/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 280/468 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 123 tickets at every delay (right 51/123): 5s -190.29 · 10s -195.49 · 20s -180.24 · 30s -174.30. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 90, of which right 62/90. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

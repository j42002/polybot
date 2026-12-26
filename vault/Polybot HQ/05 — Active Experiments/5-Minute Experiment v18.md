---
polybot_auto: true
updated: 2026-12-26 16:44 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **275 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-26 16:41 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8231 settled rounds observed · 1114 alerts (1086 delivered) · **275 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 163/7856 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 813
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1574 on 8231 rounds -> model sharper
3. **Simulated profit after fees:** -300.60 on 275 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.50 to +0.31
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 275 trades at the live 0.11 coefficient -323.94 · zero fee -153.05. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 544/1086 · 10s 475/1086 · 20s 377/1086 · 30s 276/1086
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 789 runs, stalls over 5s 84/1301612 loops, longest BTC price gap 1162.7s · checks with no market quote 3609/40459 (book fallback used 13956) · bad close samples 178 · undelivered alerts 28 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 275/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 275/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 669/1084 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 275 tickets at every delay (right 115/275): 5s -389.15 · 10s -395.53 · 20s -388.58 · 30s -300.60. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 268, of which right 183/268. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

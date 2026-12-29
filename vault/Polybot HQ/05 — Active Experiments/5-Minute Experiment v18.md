---
polybot_auto: true
updated: 2026-12-29 07:39 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **290 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-29 07:14 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8901 settled rounds observed · 1166 alerts (1135 delivered) · **290 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 175/8499 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 883
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1573 on 8901 rounds -> model sharper
3. **Simulated profit after fees:** -329.49 on 290 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.51 to +0.24
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 290 trades at the live 0.11 coefficient -354.21 · zero fee -173.21. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 580/1135 · 10s 507/1135 · 20s 395/1135 · 30s 290/1135
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 854 runs, stalls over 5s 90/1408842 loops, longest BTC price gap 1162.7s · checks with no market quote 4747/43799 (book fallback used 14322) · bad close samples 189 · undelivered alerts 31 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 290/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 290/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 694/1133 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 290 tickets at every delay (right 120/290): 5s -427.90 · 10s -434.52 · 20s -417.15 · 30s -329.49. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 289, of which right 197/289. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

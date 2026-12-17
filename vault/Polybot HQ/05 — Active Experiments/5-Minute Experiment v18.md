---
polybot_auto: true
updated: 2026-12-17 06:47 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **209 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-17 06:43 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5801 settled rounds observed · 809 alerts (793 delivered) · **209 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 124/5538 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 527
2. **Model vs market accuracy (Brier, lower is better):** model 0.1547 vs market 0.1584 on 5801 rounds -> model sharper
3. **Simulated profit after fees:** -134.93 on 209 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.26 to +0.97
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 209 trades at the live 0.11 coefficient -152.94 · zero fee -20.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 394/793 · 10s 357/793 · 20s 303/793 · 30s 209/793
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 552 runs, stalls over 5s 54/910650 loops, longest BTC price gap 21.8s · checks with no market quote 1224/28468 (book fallback used 10819) · bad close samples 116 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 209/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 209/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 487/792 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 209 tickets at every delay (right 92/209): 5s -204.28 · 10s -210.45 · 20s -204.06 · 30s -134.93. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 185, of which right 129/185. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

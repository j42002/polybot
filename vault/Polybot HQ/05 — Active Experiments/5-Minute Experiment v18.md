---
polybot_auto: true
updated: 2026-12-20 14:59 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **228 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-20 14:33 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6639 settled rounds observed · 878 alerts (860 delivered) · **228 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 141/6340 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 647
2. **Model vs market accuracy (Brier, lower is better):** model 0.1538 vs market 0.1573 on 6639 rounds -> model sharper
3. **Simulated profit after fees:** -224.34 on 228 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.54 to +0.57
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 228 trades at the live 0.11 coefficient -243.99 · zero fee -99.94. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 430/860 · 10s 385/860 · 20s 323/860 · 30s 228/860
5. **Max drawdown:** -272.47
6. **Loop health and missing data:** 636 runs, stalls over 5s 63/1049225 loops, longest BTC price gap 1162.7s · checks with no market quote 2521/32631 (book fallback used 11277) · bad close samples 148 · undelivered alerts 18 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 228/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 228/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 527/859 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 228 tickets at every delay (right 96/228): 5s -310.73 · 10s -316.37 · 20s -309.98 · 30s -224.34. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 202, of which right 140/202. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

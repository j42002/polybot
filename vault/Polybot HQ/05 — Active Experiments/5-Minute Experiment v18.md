---
polybot_auto: true
updated: 2026-12-30 17:17 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **305 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-30 16:35 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9273 settled rounds observed · 1209 alerts (1175 delivered) · **305 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 180/8856 valid rounds (2.0%) where Coinbase points at the wrong winner · missing 911
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1574 on 9273 rounds -> model sharper
3. **Simulated profit after fees:** -341.41 on 305 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.45 to +0.21
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 305 trades at the live 0.11 coefficient -367.35 · zero fee -177.32. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 606/1175 · 10s 531/1175 · 20s 411/1175 · 30s 305/1175
5. **Max drawdown:** -393.37
6. **Loop health and missing data:** 889 runs, stalls over 5s 95/1466575 loops, longest BTC price gap 1162.7s · checks with no market quote 5213/45630 (book fallback used 14699) · bad close samples 195 · undelivered alerts 34 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 305/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 305/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 719/1174 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 305 tickets at every delay (right 127/305): 5s -430.72 · 10s -437.34 · 20s -425.07 · 30s -341.41. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 301, of which right 205/301. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

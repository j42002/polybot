---
polybot_auto: true
updated: 2026-12-30 13:44 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **304 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-30 13:43 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9240 settled rounds observed · 1200 alerts (1166 delivered) · **304 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 180/8825 valid rounds (2.0%) where Coinbase points at the wrong winner · missing 909
2. **Model vs market accuracy (Brier, lower is better):** model 0.1534 vs market 0.1572 on 9240 rounds -> model sharper
3. **Simulated profit after fees:** -330.73 on 304 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.42 to +0.25
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 304 trades at the live 0.11 coefficient -356.56 · zero fee -167.32. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 602/1166 · 10s 528/1166 · 20s 410/1166 · 30s 304/1166
5. **Max drawdown:** -393.37
6. **Loop health and missing data:** 886 runs, stalls over 5s 95/1461625 loops, longest BTC price gap 1162.7s · checks with no market quote 5213/45471 (book fallback used 14633) · bad close samples 194 · undelivered alerts 34 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 304/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 304/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 712/1165 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 304 tickets at every delay (right 127/304): 5s -420.13 · 10s -426.75 · 20s -414.39 · 30s -330.73. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 298, of which right 202/298. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

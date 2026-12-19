---
polybot_auto: true
updated: 2026-12-19 20:44 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **222 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-19 20:29 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6441 settled rounds observed · 854 alerts (838 delivered) · **222 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 136/6151 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 627
2. **Model vs market accuracy (Brier, lower is better):** model 0.1537 vs market 0.1573 on 6441 rounds -> model sharper
3. **Simulated profit after fees:** -178.67 on 222 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.39 to +0.78
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 222 trades at the live 0.11 coefficient -197.86 · zero fee -57.18. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 418/838 · 10s 376/838 · 20s 316/838 · 30s 222/838
5. **Max drawdown:** -263.51
6. **Loop health and missing data:** 617 runs, stalls over 5s 60/1017887 loops, longest BTC price gap 1162.7s · checks with no market quote 2211/31642 (book fallback used 11146) · bad close samples 142 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 222/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 222/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 514/837 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 222 tickets at every delay (right 95/222): 5s -265.13 · 10s -270.70 · 20s -264.31 · 30s -178.67. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 196, of which right 136/196. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

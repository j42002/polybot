---
polybot_auto: true
updated: 2026-12-18 01:52 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **212 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-18 01:42 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5978 settled rounds observed · 823 alerts (807 delivered) · **212 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 126/5707 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 578
2. **Model vs market accuracy (Brier, lower is better):** model 0.1546 vs market 0.1585 on 5978 rounds -> model sharper
3. **Simulated profit after fees:** -166.56 on 212 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.38 to +0.81
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 212 trades at the live 0.11 coefficient -184.83 · zero fee -50.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 403/807 · 10s 363/807 · 20s 306/807 · 30s 212/807
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 572 runs, stalls over 5s 54/943650 loops, longest BTC price gap 21.8s · checks with no market quote 1511/29348 (book fallback used 10915) · bad close samples 121 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 212/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 212/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 496/806 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 212 tickets at every delay (right 92/212): 5s -235.93 · 10s -242.10 · 20s -235.69 · 30s -166.56. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 191, of which right 133/191. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

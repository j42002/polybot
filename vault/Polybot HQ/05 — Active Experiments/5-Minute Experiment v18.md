---
polybot_auto: true
updated: 2026-12-04 15:20 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **112 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-04 15:11 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2470 settled rounds observed · 381 alerts (375 delivered) · **112 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 79/2389 valid rounds (3.3%) where Coinbase points at the wrong winner · missing 159
2. **Model vs market accuracy (Brier, lower is better):** model 0.1560 vs market 0.1586 on 2470 rounds -> model sharper
3. **Simulated profit after fees:** -145.32 on 112 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.44 to +0.84
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 112 trades at the live 0.11 coefficient -154.90 · zero fee -84.75. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 189/375 · 10s 179/375 · 20s 155/375 · 30s 112/375
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 232 runs, stalls over 5s 20/382736 loops, longest BTC price gap 21.8s · checks with no market quote 353/12069 (book fallback used 4915) · bad close samples 50 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 112/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 112/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 222/374 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 112 tickets at every delay (right 47/112): 5s -162.76 · 10s -164.85 · 20s -154.50 · 30s -145.32. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 77, of which right 52/77. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

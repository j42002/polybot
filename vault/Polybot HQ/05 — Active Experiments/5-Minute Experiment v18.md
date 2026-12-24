---
polybot_auto: true
updated: 2026-12-24 06:55 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **258 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-24 06:37 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7593 settled rounds observed · 1018 alerts (996 delivered) · **258 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 153/7250 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 749
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1573 on 7593 rounds -> model sharper
3. **Simulated profit after fees:** -342.30 on 258 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.77 to +0.12
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 258 trades at the live 0.11 coefficient -364.39 · zero fee -202.64. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 493/996 · 10s 429/996 · 20s 355/996 · 30s 258/996
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 728 runs, stalls over 5s 71/1200996 loops, longest BTC price gap 1162.7s · checks with no market quote 3212/37331 (book fallback used 12806) · bad close samples 166 · undelivered alerts 22 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 258/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 258/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 607/995 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 258 tickets at every delay (right 105/258): 5s -442.38 · 10s -448.78 · 20s -430.25 · 30s -342.30. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 235, of which right 159/235. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

---
polybot_auto: true
updated: 2026-12-18 16:55 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **215 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-18 16:55 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6149 settled rounds observed · 833 alerts (817 delivered) · **215 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 127/5871 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 589
2. **Model vs market accuracy (Brier, lower is better):** model 0.1542 vs market 0.1579 on 6149 rounds -> model sharper
3. **Simulated profit after fees:** -198.22 on 215 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.50 to +0.66
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 215 trades at the live 0.11 coefficient -216.76 · zero fee -80.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 408/817 · 10s 368/817 · 20s 309/817 · 30s 215/817
5. **Max drawdown:** -246.35
6. **Loop health and missing data:** 588 runs, stalls over 5s 59/970042 loops, longest BTC price gap 21.8s · checks with no market quote 1767/30188 (book fallback used 10994) · bad close samples 124 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 215/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 215/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 503/816 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 215 tickets at every delay (right 92/215): 5s -267.54 · 10s -273.81 · 20s -267.35 · 30s -198.22. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 193, of which right 135/193. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

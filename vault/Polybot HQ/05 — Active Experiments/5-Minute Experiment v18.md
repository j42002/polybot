---
polybot_auto: true
updated: 2026-12-19 09:37 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **218 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-19 09:04 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6327 settled rounds observed · 845 alerts (829 delivered) · **218 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 127/6043 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 603
2. **Model vs market accuracy (Brier, lower is better):** model 0.1534 vs market 0.1571 on 6327 rounds -> model sharper
3. **Simulated profit after fees:** -204.89 on 218 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.51 to +0.63
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 218 trades at the live 0.11 coefficient -223.69 · zero fee -85.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 413/829 · 10s 372/829 · 20s 312/829 · 30s 218/829
5. **Max drawdown:** -253.02
6. **Loop health and missing data:** 605 runs, stalls over 5s 60/998088 loops, longest BTC price gap 21.8s · checks with no market quote 2035/31077 (book fallback used 11091) · bad close samples 127 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 218/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 218/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 510/828 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 218 tickets at every delay (right 93/218): 5s -272.91 · 10s -280.48 · 20s -274.02 · 30s -204.89. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 195, of which right 136/195. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

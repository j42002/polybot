---
polybot_auto: true
updated: 2026-12-17 00:41 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **206 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-17 00:05 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5726 settled rounds observed · 797 alerts (781 delivered) · **206 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 124/5468 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 520
2. **Model vs market accuracy (Brier, lower is better):** model 0.1547 vs market 0.1585 on 5726 rounds -> model sharper
3. **Simulated profit after fees:** -125.94 on 206 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.24 to +1.01
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 206 trades at the live 0.11 coefficient -143.68 · zero fee -13.61. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 386/781 · 10s 352/781 · 20s 299/781 · 30s 206/781
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 545 runs, stalls over 5s 53/899101 loops, longest BTC price gap 21.8s · checks with no market quote 1200/28103 (book fallback used 10708) · bad close samples 114 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 206/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 206/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 480/780 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 206 tickets at every delay (right 91/206): 5s -195.31 · 10s -201.48 · 20s -195.07 · 30s -125.94. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 180, of which right 126/180. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

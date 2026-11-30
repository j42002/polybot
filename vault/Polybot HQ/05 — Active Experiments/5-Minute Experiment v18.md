---
polybot_auto: true
updated: 2026-11-30 02:56 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **70 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-11-30 02:54 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1238 settled rounds observed · 220 alerts (215 delivered) · **70 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 48/1209 valid rounds (4.0%) where Coinbase points at the wrong winner · missing 66
2. **Model vs market accuracy (Brier, lower is better):** model 0.1590 vs market 0.1616 on 1238 rounds -> model sharper
3. **Simulated profit after fees:** -20.87 on 70 trades of $10 · win rate 46% vs break-even 47%, 95% range per trade -3.09 to +2.49
4. **Quote available at simulated tap (size not verified):** 5s 98/215 · 10s 96/215 · 20s 87/215 · 30s 70/215
5. **Max drawdown:** -75.85
6. **Loop health and missing data:** 116 runs, stalls over 5s 19/191347 loops, longest BTC price gap 21.8s · checks with no market quote 144/6068 (book fallback used 2432) · bad close samples 28 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 70/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 70/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 127/215 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 70 tickets at every delay (right 32/70): 5s -49.56 · 10s -51.61 · 20s -40.49 · 30s -20.87. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 28, of which right 19/28. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

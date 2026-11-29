---
polybot_auto: true
updated: 2026-11-29 12:33 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **60 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-11-29 12:08 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1066 settled rounds observed · 195 alerts (190 delivered) · **60 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 42/1041 valid rounds (4.0%) where Coinbase points at the wrong winner · missing 58
2. **Model vs market accuracy (Brier, lower is better):** model 0.1579 vs market 0.1607 on 1066 rounds -> model sharper
3. **Simulated profit after fees:** -10.74 on 60 trades of $10 · win rate 47% vs break-even 47%, 95% range per trade -3.19 to +2.83
4. **Quote available at simulated tap (size not verified):** 5s 83/190 · 10s 81/190 · 20s 74/190 · 30s 60/190
5. **Max drawdown:** -74.45
6. **Loop health and missing data:** 100 runs, stalls over 5s 18/164948 loops, longest BTC price gap 21.8s · checks with no market quote 110/5225 (book fallback used 2127) · bad close samples 24 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 60/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 60/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 116/190 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 60 tickets at every delay (right 28/60): 5s -38.61 · 10s -40.77 · 20s -28.30 · 30s -10.74. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 23, of which right 17/23. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

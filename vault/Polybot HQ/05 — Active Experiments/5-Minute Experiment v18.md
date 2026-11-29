---
polybot_auto: true
updated: 2026-11-29 11:13 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **59 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-11-29 11:12 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1054 settled rounds observed · 194 alerts (189 delivered) · **59 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 41/1029 valid rounds (4.0%) where Coinbase points at the wrong winner · missing 59
2. **Model vs market accuracy (Brier, lower is better):** model 0.1582 vs market 0.1612 on 1054 rounds -> model sharper
3. **Simulated profit after fees:** -0.03 on 59 trades of $10 · win rate 47% vs break-even 48%, 95% range per trade -3.04 to +3.04
4. **Quote available at simulated tap (size not verified):** 5s 83/189 · 10s 81/189 · 20s 74/189 · 30s 60/189
5. **Max drawdown:** -74.45
6. **Loop health and missing data:** 99 runs, stalls over 5s 18/163298 loops, longest BTC price gap 21.8s · checks with no market quote 110/5172 (book fallback used 2106) · bad close samples 24 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 59/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 59/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 115/188 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 59 tickets at every delay (right 28/59): 5s -28.01 · 10s -30.17 · 20s -17.70 · 30s -0.03. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 23, of which right 17/23. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

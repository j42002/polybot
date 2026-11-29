---
polybot_auto: true
updated: 2026-11-29 22:57 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **67 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-11-29 22:17 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1182 settled rounds observed · 211 alerts (206 delivered) · **67 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 46/1154 valid rounds (4.0%) where Coinbase points at the wrong winner · missing 66
2. **Model vs market accuracy (Brier, lower is better):** model 0.1596 vs market 0.1624 on 1182 rounds -> model sharper
3. **Simulated profit after fees:** -6.67 on 67 trades of $10 · win rate 46% vs break-even 48%, 95% range per trade -2.97 to +2.77
4. **Quote available at simulated tap (size not verified):** 5s 95/206 · 10s 93/206 · 20s 84/206 · 30s 67/206
5. **Max drawdown:** -75.85
6. **Loop health and missing data:** 111 runs, stalls over 5s 19/183097 loops, longest BTC price gap 21.8s · checks with no market quote 123/5799 (book fallback used 2344) · bad close samples 27 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 67/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 67/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 122/205 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 67 tickets at every delay (right 31/67): 5s -35.43 · 10s -37.48 · 20s -26.36 · 30s -6.67. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 27, of which right 19/27. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

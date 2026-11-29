---
polybot_auto: true
updated: 2026-11-29 20:52 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **65 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-11-29 20:26 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1160 settled rounds observed · 207 alerts (202 delivered) · **65 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 45/1132 valid rounds (4.0%) where Coinbase points at the wrong winner · missing 66
2. **Model vs market accuracy (Brier, lower is better):** model 0.1596 vs market 0.1620 on 1160 rounds -> model sharper
3. **Simulated profit after fees:** -12.66 on 65 trades of $10 · win rate 46% vs break-even 48%, 95% range per trade -3.10 to +2.71
4. **Quote available at simulated tap (size not verified):** 5s 91/202 · 10s 89/202 · 20s 81/202 · 30s 65/202
5. **Max drawdown:** -75.85
6. **Loop health and missing data:** 109 runs, stalls over 5s 19/179797 loops, longest BTC price gap 21.8s · checks with no market quote 121/5696 (book fallback used 2291) · bad close samples 27 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 65/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 65/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 120/202 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 65 tickets at every delay (right 30/65): 5s -41.40 · 10s -43.45 · 20s -32.35 · 30s -12.66. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 26, of which right 18/26. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

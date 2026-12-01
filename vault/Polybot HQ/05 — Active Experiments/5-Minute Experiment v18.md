---
polybot_auto: true
updated: 2026-12-01 05:20 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **89 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-01 04:43 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1538 settled rounds observed · 272 alerts (267 delivered) · **89 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 59/1501 valid rounds (3.9%) where Coinbase points at the wrong winner · missing 81
2. **Model vs market accuracy (Brier, lower is better):** model 0.1579 vs market 0.1597 on 1538 rounds -> model sharper
3. **Simulated profit after fees:** -109.40 on 89 trades of $10 · win rate 43% vs break-even 46%, 95% range per trade -3.62 to +1.16
4. **Quote available at simulated tap (size not verified):** 5s 134/267 · 10s 129/267 · 20s 116/267 · 30s 89/267
5. **Max drawdown:** -157.53
6. **Loop health and missing data:** 144 runs, stalls over 5s 19/237545 loops, longest BTC price gap 21.8s · checks with no market quote 176/7526 (book fallback used 3075) · bad close samples 33 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 89/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 89/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 155/267 delivered alerts (58%) vs average break-even 51% at the alert price.
- Same 89 tickets at every delay (right 38/89): 5s -131.04 · 10s -133.05 · 20s -122.00 · 30s -109.40. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 45, of which right 27/45. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

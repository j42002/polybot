---
polybot_auto: true
updated: 2026-12-02 00:06 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **97 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-01 23:11 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1749 settled rounds observed · 300 alerts (294 delivered) · **97 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 64/1703 valid rounds (3.8%) where Coinbase points at the wrong winner · missing 97
2. **Model vs market accuracy (Brier, lower is better):** model 0.1565 vs market 0.1586 on 1749 rounds -> model sharper
3. **Simulated profit after fees:** -114.66 on 97 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.50 to +1.13
4. **Quote available at simulated tap (size not verified):** 5s 148/294 · 10s 140/294 · 20s 126/294 · 30s 97/294
5. **Max drawdown:** -167.79
6. **Loop health and missing data:** 164 runs, stalls over 5s 20/270537 loops, longest BTC price gap 21.8s · checks with no market quote 198/8560 (book fallback used 3534) · bad close samples 38 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 97/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 97/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 173/294 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 97 tickets at every delay (right 41/97): 5s -132.82 · 10s -134.80 · 20s -127.62 · 30s -114.66. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 51, of which right 31/51. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

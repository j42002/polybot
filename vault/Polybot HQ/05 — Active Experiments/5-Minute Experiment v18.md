---
polybot_auto: true
updated: 2026-12-02 23:37 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **101 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-02 23:19 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2029 settled rounds observed · 325 alerts (319 delivered) · **101 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 72/1978 valid rounds (3.6%) where Coinbase points at the wrong winner · missing 108
2. **Model vs market accuracy (Brier, lower is better):** model 0.1562 vs market 0.1577 on 2029 rounds -> model sharper
3. **Simulated profit after fees:** -138.56 on 101 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.62 to +0.88
4. **Quote available at simulated tap (size not verified):** 5s 160/319 · 10s 151/319 · 20s 135/319 · 30s 102/319
5. **Max drawdown:** -186.69
6. **Loop health and missing data:** 190 runs, stalls over 5s 20/313436 loops, longest BTC price gap 21.8s · checks with no market quote 243/9925 (book fallback used 4088) · bad close samples 42 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 101/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 101/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 191/318 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 101 tickets at every delay (right 42/101): 5s -154.66 · 10s -156.64 · 20s -151.39 · 30s -138.56. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 58, of which right 38/58. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

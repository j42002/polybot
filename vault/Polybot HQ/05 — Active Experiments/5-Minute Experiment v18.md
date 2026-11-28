---
polybot_auto: true
updated: 2026-11-28 21:22 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **38 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-11-28 21:21 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 893 settled rounds observed · 156 alerts (151 delivered) · **38 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 30/873 valid rounds (3.4%) where Coinbase points at the wrong winner · missing 50
2. **Model vs market accuracy (Brier, lower is better):** model 0.1589 vs market 0.1624 on 893 rounds -> model sharper
3. **Simulated profit after fees:** +35.10 on 38 trades of $10 · win rate 53% vs break-even 49%, 95% range per trade -2.77 to +4.62
4. **Quote available at simulated tap (size not verified):** 5s 53/151 · 10s 51/151 · 20s 44/151 · 30s 38/151
5. **Max drawdown:** -60.71
6. **Loop health and missing data:** 84 runs, stalls over 5s 15/138555 loops, longest BTC price gap 21.8s · checks with no market quote 104/4385 (book fallback used 1796) · bad close samples 20 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 38/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 38/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 94/151 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 38 tickets at every delay (right 20/38): 5s +30.17 · 10s +28.26 · 20s +33.35 · 30s +35.10. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 15, of which right 11/15. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

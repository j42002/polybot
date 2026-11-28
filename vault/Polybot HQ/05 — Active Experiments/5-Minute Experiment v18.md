---
polybot_auto: true
updated: 2026-11-28 20:33 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **36 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-11-28 20:26 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 882 settled rounds observed · 154 alerts (149 delivered) · **36 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 28/862 valid rounds (3.2%) where Coinbase points at the wrong winner · missing 50
2. **Model vs market accuracy (Brier, lower is better):** model 0.1591 vs market 0.1626 on 882 rounds -> model sharper
3. **Simulated profit after fees:** +28.52 on 36 trades of $10 · win rate 53% vs break-even 49%, 95% range per trade -2.95 to +4.54
4. **Quote available at simulated tap (size not verified):** 5s 51/149 · 10s 49/149 · 20s 42/149 · 30s 36/149
5. **Max drawdown:** -60.71
6. **Loop health and missing data:** 83 runs, stalls over 5s 15/136905 loops, longest BTC price gap 21.8s · checks with no market quote 104/4333 (book fallback used 1770) · bad close samples 20 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 36/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 36/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 93/149 delivered alerts (62%) vs average break-even 52% at the alert price.
- Same 36 tickets at every delay (right 19/36): 5s +22.83 · 10s +20.90 · 20s +25.99 · 30s +28.52. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 15, of which right 11/15. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

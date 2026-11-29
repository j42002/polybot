---
polybot_auto: true
updated: 2026-11-29 00:10 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **39 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-11-29 00:08 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 927 settled rounds observed · 161 alerts (156 delivered) · **39 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 34/907 valid rounds (3.7%) where Coinbase points at the wrong winner · missing 49
2. **Model vs market accuracy (Brier, lower is better):** model 0.1596 vs market 0.1632 on 927 rounds -> model sharper
3. **Simulated profit after fees:** +24.71 on 39 trades of $10 · win rate 51% vs break-even 49%, 95% range per trade -3.01 to +4.28
4. **Quote available at simulated tap (size not verified):** 5s 54/156 · 10s 52/156 · 20s 45/156 · 30s 39/156
5. **Max drawdown:** -60.71
6. **Loop health and missing data:** 87 runs, stalls over 5s 15/143505 loops, longest BTC price gap 21.8s · checks with no market quote 104/4545 (book fallback used 1868) · bad close samples 20 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 39/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 39/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 98/156 delivered alerts (63%) vs average break-even 51% at the alert price.
- Same 39 tickets at every delay (right 20/39): 5s +19.78 · 10s +17.87 · 20s +22.96 · 30s +24.71. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 15, of which right 11/15. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

---
polybot_auto: true
updated: 2026-11-29 02:54 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **47 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-11-29 02:53 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 960 settled rounds observed · 174 alerts (169 delivered) · **47 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 36/940 valid rounds (3.8%) where Coinbase points at the wrong winner · missing 49
2. **Model vs market accuracy (Brier, lower is better):** model 0.1598 vs market 0.1632 on 960 rounds -> model sharper
3. **Simulated profit after fees:** +27.10 on 47 trades of $10 · win rate 51% vs break-even 49%, 95% range per trade -2.77 to +3.92
4. **Quote available at simulated tap (size not verified):** 5s 64/169 · 10s 62/169 · 20s 55/169 · 30s 48/169
5. **Max drawdown:** -60.71
6. **Loop health and missing data:** 90 runs, stalls over 5s 15/148454 loops, longest BTC price gap 21.8s · checks with no market quote 104/4707 (book fallback used 1917) · bad close samples 20 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 47/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 47/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 104/168 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 47 tickets at every delay (right 24/47): 5s +18.96 · 10s +16.80 · 20s +29.27 · 30s +27.10. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 16, of which right 11/16. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

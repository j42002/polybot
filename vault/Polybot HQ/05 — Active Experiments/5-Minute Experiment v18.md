---
polybot_auto: true
updated: 2026-12-13 23:01 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **188 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-13 23:01 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4916 settled rounds observed · 722 alerts (708 delivered) · **188 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 114/4702 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 440
2. **Model vs market accuracy (Brier, lower is better):** model 0.1549 vs market 0.1590 on 4916 rounds -> model sharper
3. **Simulated profit after fees:** -83.81 on 188 trades of $10 · win rate 45% vs break-even 45%, 95% range per trade -2.13 to +1.24
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 188 trades at the live 0.11 coefficient -99.92 · zero fee +18.10. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 336/708 · 10s 310/708 · 20s 265/708 · 30s 188/708
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 468 runs, stalls over 5s 47/772069 loops, longest BTC price gap 21.8s · checks with no market quote 1175/24179 (book fallback used 8995) · bad close samples 99 · undelivered alerts 14 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 188/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 188/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 433/707 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 188 tickets at every delay (right 85/188): 5s -140.15 · 10s -146.28 · 20s -139.73 · 30s -83.81. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 148, of which right 99/148. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

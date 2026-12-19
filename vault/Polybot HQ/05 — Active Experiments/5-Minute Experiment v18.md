---
polybot_auto: true
updated: 2026-12-19 01:51 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **217 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-19 01:28 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6245 settled rounds observed · 840 alerts (824 delivered) · **217 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 127/5962 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 597
2. **Model vs market accuracy (Brier, lower is better):** model 0.1539 vs market 0.1576 on 6245 rounds -> model sharper
3. **Simulated profit after fees:** -194.41 on 217 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.47 to +0.68
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 217 trades at the live 0.11 coefficient -213.13 · zero fee -75.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 410/824 · 10s 370/824 · 20s 311/824 · 30s 217/824
5. **Max drawdown:** -246.35
6. **Loop health and missing data:** 597 runs, stalls over 5s 59/984891 loops, longest BTC price gap 21.8s · checks with no market quote 1905/30658 (book fallback used 11054) · bad close samples 126 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 217/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 217/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 508/823 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 217 tickets at every delay (right 93/217): 5s -262.43 · 10s -270.00 · 20s -263.54 · 30s -194.41. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 193, of which right 135/193. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

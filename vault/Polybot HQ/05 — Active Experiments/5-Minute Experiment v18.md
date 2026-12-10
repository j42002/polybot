---
polybot_auto: true
updated: 2026-12-10 01:29 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **152 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-10 01:06 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3914 settled rounds observed · 591 alerts (583 delivered) · **152 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 94/3738 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 315
2. **Model vs market accuracy (Brier, lower is better):** model 0.1546 vs market 0.1585 on 3914 rounds -> model sharper
3. **Simulated profit after fees:** -168.43 on 152 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.98 to +0.76
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 152 trades at the live 0.11 coefficient -181.52 · zero fee -85.66. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 266/583 · 10s 246/583 · 20s 209/583 · 30s 152/583
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 369 runs, stalls over 5s 33/608757 loops, longest BTC price gap 21.8s · checks with no market quote 599/19170 (book fallback used 7367) · bad close samples 77 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 152/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 152/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 355/582 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 152 tickets at every delay (right 64/152): 5s -207.50 · 10s -215.29 · 20s -202.61 · 30s -168.43. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 114, of which right 80/114. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

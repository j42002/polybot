---
polybot_auto: true
updated: 2026-12-15 15:53 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **194 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-15 15:48 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5380 settled rounds observed · 761 alerts (746 delivered) · **194 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 120/5142 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 473
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1580 on 5380 rounds -> model sharper
3. **Simulated profit after fees:** -147.35 on 194 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.41 to +0.90
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 194 trades at the live 0.11 coefficient -164.02 · zero fee -41.90. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 362/746 · 10s 331/746 · 20s 283/746 · 30s 195/746
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 511 runs, stalls over 5s 50/843010 loops, longest BTC price gap 21.8s · checks with no market quote 1198/26425 (book fallback used 9965) · bad close samples 107 · undelivered alerts 15 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 194/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 194/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 456/744 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 194 tickets at every delay (right 85/194): 5s -203.53 · 10s -209.72 · 20s -203.31 · 30s -147.35. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 167, of which right 116/167. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

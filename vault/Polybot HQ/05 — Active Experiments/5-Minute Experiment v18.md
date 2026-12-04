---
polybot_auto: true
updated: 2026-12-04 18:02 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **113 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-04 18:02 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2501 settled rounds observed · 384 alerts (378 delivered) · **113 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 81/2419 valid rounds (3.3%) where Coinbase points at the wrong winner · missing 162
2. **Model vs market accuracy (Brier, lower is better):** model 0.1561 vs market 0.1588 on 2501 rounds -> model sharper
3. **Simulated profit after fees:** -155.91 on 113 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.50 to +0.75
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 113 trades at the live 0.11 coefficient -165.58 · zero fee -94.75. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 191/378 · 10s 181/378 · 20s 157/378 · 30s 113/378
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 235 runs, stalls over 5s 20/387686 loops, longest BTC price gap 21.8s · checks with no market quote 356/12225 (book fallback used 4972) · bad close samples 50 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 113/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 113/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 223/378 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 113 tickets at every delay (right 47/113): 5s -173.38 · 10s -175.47 · 20s -165.09 · 30s -155.91. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 78, of which right 53/78. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

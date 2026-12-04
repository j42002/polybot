---
polybot_auto: true
updated: 2026-12-04 10:44 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **109 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-04 10:27 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2426 settled rounds observed · 369 alerts (363 delivered) · **109 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 78/2347 valid rounds (3.3%) where Coinbase points at the wrong winner · missing 146
2. **Model vs market accuracy (Brier, lower is better):** model 0.1561 vs market 0.1587 on 2426 rounds -> model sharper
3. **Simulated profit after fees:** -138.60 on 109 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.44 to +0.89
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 109 trades at the live 0.11 coefficient -147.91 · zero fee -79.75. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 184/363 · 10s 174/363 · 20s 152/363 · 30s 109/363
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 227 runs, stalls over 5s 20/374486 loops, longest BTC price gap 21.8s · checks with no market quote 344/11858 (book fallback used 4815) · bad close samples 48 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 109/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 109/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 217/363 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 109 tickets at every delay (right 46/109): 5s -159.63 · 10s -161.72 · 20s -151.43 · 30s -138.60. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 75, of which right 50/75. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

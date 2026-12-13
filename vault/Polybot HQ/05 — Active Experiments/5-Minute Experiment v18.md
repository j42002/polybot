---
polybot_auto: true
updated: 2026-12-13 13:41 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **185 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-13 13:31 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4813 settled rounds observed · 710 alerts (697 delivered) · **185 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 112/4603 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 429
2. **Model vs market accuracy (Brier, lower is better):** model 0.1546 vs market 0.1585 on 4813 rounds -> model sharper
3. **Simulated profit after fees:** -96.22 on 185 trades of $10 · win rate 45% vs break-even 45%, 95% range per trade -2.22 to +1.18
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 185 trades at the live 0.11 coefficient -112.05 · zero fee +3.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 326/697 · 10s 302/697 · 20s 258/697 · 30s 185/697
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 458 runs, stalls over 5s 44/755576 loops, longest BTC price gap 21.8s · checks with no market quote 1134/23655 (book fallback used 8814) · bad close samples 95 · undelivered alerts 13 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 185/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 185/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 427/696 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 185 tickets at every delay (right 83/185): 5s -152.76 · 10s -158.89 · 20s -152.34 · 30s -96.22. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 141, of which right 95/141. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

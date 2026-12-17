---
polybot_auto: true
updated: 2026-12-17 02:56 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **207 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-17 02:56 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5758 settled rounds observed · 803 alerts (787 delivered) · **207 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 124/5498 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 523
2. **Model vs market accuracy (Brier, lower is better):** model 0.1548 vs market 0.1586 on 5758 rounds -> model sharper
3. **Simulated profit after fees:** -136.53 on 207 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.28 to +0.96
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 207 trades at the live 0.11 coefficient -154.36 · zero fee -23.61. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 389/787 · 10s 354/787 · 20s 301/787 · 30s 207/787
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 548 runs, stalls over 5s 53/904051 loops, longest BTC price gap 21.8s · checks with no market quote 1200/28259 (book fallback used 10760) · bad close samples 115 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 207/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 207/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 483/786 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 207 tickets at every delay (right 91/207): 5s -205.88 · 10s -212.05 · 20s -205.66 · 30s -136.53. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 182, of which right 127/182. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

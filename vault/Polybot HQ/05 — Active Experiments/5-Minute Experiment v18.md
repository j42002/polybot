---
polybot_auto: true
updated: 2026-12-08 07:48 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **136 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-08 07:21 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3445 settled rounds observed · 522 alerts (515 delivered) · **136 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 90/3291 valid rounds (2.7%) where Coinbase points at the wrong winner · missing 278
2. **Model vs market accuracy (Brier, lower is better):** model 0.1545 vs market 0.1582 on 3445 rounds -> model sharper
3. **Simulated profit after fees:** -154.11 on 136 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.12 to +0.85
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 136 trades at the live 0.11 coefficient -165.76 · zero fee -80.38. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 237/515 · 10s 222/515 · 20s 187/515 · 30s 136/515
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 325 runs, stalls over 5s 24/536176 loops, longest BTC price gap 21.8s · checks with no market quote 518/16874 (book fallback used 6472) · bad close samples 70 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 136/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 136/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 310/514 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 136 tickets at every delay (right 57/136): 5s -187.05 · 10s -192.11 · 20s -176.81 · 30s -154.11. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 101, of which right 71/101. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

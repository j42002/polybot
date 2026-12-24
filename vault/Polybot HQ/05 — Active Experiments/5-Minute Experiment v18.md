---
polybot_auto: true
updated: 2026-12-24 17:05 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **264 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-24 17:05 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7697 settled rounds observed · 1044 alerts (1021 delivered) · **264 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 154/7351 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 769
2. **Model vs market accuracy (Brier, lower is better):** model 0.1534 vs market 0.1572 on 7697 rounds -> model sharper
3. **Simulated profit after fees:** -282.79 on 264 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.51 to +0.37
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 264 trades at the live 0.11 coefficient -305.40 · zero fee -139.86. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 506/1021 · 10s 441/1021 · 20s 361/1021 · 30s 264/1021
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 739 runs, stalls over 5s 73/1219140 loops, longest BTC price gap 1162.7s · checks with no market quote 3277/37851 (book fallback used 13044) · bad close samples 168 · undelivered alerts 23 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 264/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 264/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 627/1020 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 264 tickets at every delay (right 110/264): 5s -374.22 · 10s -380.62 · 20s -370.74 · 30s -282.79. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 242, of which right 165/242. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

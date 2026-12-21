---
polybot_auto: true
updated: 2026-12-21 21:17 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **237 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-21 20:35 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6972 settled rounds observed · 929 alerts (910 delivered) · **237 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 146/6657 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 671
2. **Model vs market accuracy (Brier, lower is better):** model 0.1540 vs market 0.1577 on 6972 rounds -> model sharper
3. **Simulated profit after fees:** -240.60 on 237 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.53 to +0.50
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 237 trades at the live 0.11 coefficient -260.92 · zero fee -112.02. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 445/910 · 10s 395/910 · 20s 332/910 · 30s 237/910
5. **Max drawdown:** -295.87
6. **Loop health and missing data:** 667 runs, stalls over 5s 65/1100367 loops, longest BTC price gap 1162.7s · checks with no market quote 2691/34258 (book fallback used 11816) · bad close samples 153 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 237/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 237/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 560/908 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 237 tickets at every delay (right 100/237): 5s -336.77 · 10s -342.43 · 20s -328.55 · 30s -240.60. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 208, of which right 142/208. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

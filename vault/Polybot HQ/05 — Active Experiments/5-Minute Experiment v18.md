---
polybot_auto: true
updated: 2026-12-19 19:33 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **221 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-19 19:32 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6430 settled rounds observed · 854 alerts (838 delivered) · **221 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 134/6140 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 627
2. **Model vs market accuracy (Brier, lower is better):** model 0.1537 vs market 0.1573 on 6430 rounds -> model sharper
3. **Simulated profit after fees:** -209.61 on 221 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.51 to +0.61
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 221 trades at the live 0.11 coefficient -228.69 · zero fee -88.85. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 418/838 · 10s 376/838 · 20s 316/838 · 30s 222/838
5. **Max drawdown:** -263.51
6. **Loop health and missing data:** 616 runs, stalls over 5s 60/1016237 loops, longest BTC price gap 1162.7s · checks with no market quote 2200/31589 (book fallback used 11143) · bad close samples 142 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 221/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 221/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 513/836 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 221 tickets at every delay (right 94/221): 5s -279.56 · 10s -285.13 · 20s -278.74 · 30s -209.61. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 196, of which right 136/196. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

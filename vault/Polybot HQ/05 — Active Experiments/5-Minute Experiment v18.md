---
polybot_auto: true
updated: 2026-12-24 22:48 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **265 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-24 22:48 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7762 settled rounds observed · 1060 alerts (1036 delivered) · **265 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 154/7412 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 774
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1573 on 7762 rounds -> model sharper
3. **Simulated profit after fees:** -271.09 on 265 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.46 to +0.41
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 265 trades at the live 0.11 coefficient -293.78 · zero fee -127.64. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 512/1036 · 10s 446/1036 · 20s 362/1036 · 30s 265/1036
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 745 runs, stalls over 5s 78/1229030 loops, longest BTC price gap 1162.7s · checks with no market quote 3277/38164 (book fallback used 13190) · bad close samples 169 · undelivered alerts 24 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 265/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 265/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 636/1034 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 265 tickets at every delay (right 111/265): 5s -362.52 · 10s -368.92 · 20s -359.04 · 30s -271.09. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 247, of which right 168/247. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

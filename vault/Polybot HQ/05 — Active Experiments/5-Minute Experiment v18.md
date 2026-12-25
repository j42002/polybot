---
polybot_auto: true
updated: 2026-12-25 18:59 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **273 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-25 18:47 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7988 settled rounds observed · 1097 alerts (1072 delivered) · **273 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 156/7624 valid rounds (2.0%) where Coinbase points at the wrong winner · missing 793
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1575 on 7988 rounds -> model sharper
3. **Simulated profit after fees:** -279.79 on 273 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.43 to +0.38
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 273 trades at the live 0.11 coefficient -302.99 · zero fee -133.05. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 537/1072 · 10s 469/1072 · 20s 373/1072 · 30s 273/1072
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 766 runs, stalls over 5s 80/1263675 loops, longest BTC price gap 1162.7s · checks with no market quote 3286/39262 (book fallback used 13703) · bad close samples 174 · undelivered alerts 25 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 273/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 273/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 660/1070 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 273 tickets at every delay (right 115/273): 5s -368.31 · 10s -374.69 · 20s -367.74 · 30s -279.79. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 263, of which right 179/263. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

---
polybot_auto: true
updated: 2026-12-27 07:03 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **282 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-27 06:58 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8389 settled rounds observed · 1127 alerts (1099 delivered) · **282 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 167/8008 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 826
2. **Model vs market accuracy (Brier, lower is better):** model 0.1541 vs market 0.1576 on 8389 rounds -> model sharper
3. **Simulated profit after fees:** -290.09 on 282 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.42 to +0.37
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 282 trades at the live 0.11 coefficient -314.02 · zero fee -138.76. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 555/1099 · 10s 485/1099 · 20s 384/1099 · 30s 282/1099
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 804 runs, stalls over 5s 84/1326362 loops, longest BTC price gap 1162.7s · checks with no market quote 3861/41242 (book fallback used 14036) · bad close samples 180 · undelivered alerts 28 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 282/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 282/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 675/1098 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 282 tickets at every delay (right 118/282): 5s -388.91 · 10s -395.29 · 20s -377.86 · 30s -290.09. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 273, of which right 186/273. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

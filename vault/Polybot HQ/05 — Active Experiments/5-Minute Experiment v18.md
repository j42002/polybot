---
polybot_auto: true
updated: 2026-12-22 04:12 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **243 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-22 04:12 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7047 settled rounds observed · 945 alerts (926 delivered) · **243 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 146/6726 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 690
2. **Model vs market accuracy (Brier, lower is better):** model 0.1540 vs market 0.1577 on 7047 rounds -> model sharper
3. **Simulated profit after fees:** -280.60 on 243 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.65 to +0.34
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 243 trades at the live 0.11 coefficient -301.43 · zero fee -148.76. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 459/926 · 10s 404/926 · 20s 339/926 · 30s 243/926
5. **Max drawdown:** -330.94
6. **Loop health and missing data:** 675 runs, stalls over 5s 66/1113564 loops, longest BTC price gap 1162.7s · checks with no market quote 2696/34624 (book fallback used 11965) · bad close samples 155 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 243/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 243/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 566/925 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 243 tickets at every delay (right 101/243): 5s -376.81 · 10s -382.43 · 20s -368.55 · 30s -280.60. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 216, of which right 145/216. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

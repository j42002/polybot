---
polybot_auto: true
updated: 2026-12-10 18:11 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **157 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-10 18:10 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4082 settled rounds observed · 621 alerts (613 delivered) · **157 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 96/3900 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 351
2. **Model vs market accuracy (Brier, lower is better):** model 0.1542 vs market 0.1581 on 4082 rounds -> model sharper
3. **Simulated profit after fees:** -177.44 on 157 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.96 to +0.70
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 157 trades at the live 0.11 coefficient -190.95 · zero fee -92.10. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 273/613 · 10s 253/613 · 20s 216/613 · 30s 157/613
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 387 runs, stalls over 5s 33/638457 loops, longest BTC price gap 21.8s · checks with no market quote 644/20003 (book fallback used 7629) · bad close samples 81 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 157/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 157/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 375/612 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 157 tickets at every delay (right 66/157): 5s -216.50 · 10s -224.29 · 20s -211.61 · 30s -177.44. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 116, of which right 81/116. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

---
polybot_auto: true
updated: 2026-12-23 07:07 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **251 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-23 06:50 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7341 settled rounds observed · 981 alerts (962 delivered) · **251 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 149/7009 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 715
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1574 on 7341 rounds -> model sharper
3. **Simulated profit after fees:** -314.39 on 251 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.72 to +0.22
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 251 trades at the live 0.11 coefficient -335.92 · zero fee -178.19. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 480/962 · 10s 417/962 · 20s 347/962 · 30s 251/962
5. **Max drawdown:** -374.55
6. **Loop health and missing data:** 703 runs, stalls over 5s 67/1159761 loops, longest BTC price gap 1162.7s · checks with no market quote 3056/36085 (book fallback used 12277) · bad close samples 161 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 251/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 251/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 588/960 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 251 tickets at every delay (right 103/251): 5s -415.32 · 10s -422.36 · 20s -402.34 · 30s -314.39. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 228, of which right 155/228. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

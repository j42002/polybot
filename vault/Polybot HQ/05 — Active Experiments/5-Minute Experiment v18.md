---
polybot_auto: true
updated: 2026-12-10 03:00 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **154 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-10 03:00 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3935 settled rounds observed · 598 alerts (590 delivered) · **154 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 94/3760 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 315
2. **Model vs market accuracy (Brier, lower is better):** model 0.1545 vs market 0.1584 on 3935 rounds -> model sharper
3. **Simulated profit after fees:** -189.45 on 154 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.08 to +0.62
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 154 trades at the live 0.11 coefficient -202.70 · zero fee -105.66. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 268/590 · 10s 248/590 · 20s 211/590 · 30s 154/590
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 371 runs, stalls over 5s 33/612057 loops, longest BTC price gap 21.8s · checks with no market quote 601/19276 (book fallback used 7401) · bad close samples 77 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 154/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 154/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 357/588 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 154 tickets at every delay (right 64/154): 5s -228.51 · 10s -236.30 · 20s -223.62 · 30s -189.45. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 114, of which right 80/114. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

---
polybot_auto: true
updated: 2026-12-10 07:47 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **155 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-10 07:44 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3988 settled rounds observed · 608 alerts (600 delivered) · **155 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 94/3811 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 319
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1582 on 3988 rounds -> model sharper
3. **Simulated profit after fees:** -179.11 on 155 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.00 to +0.69
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 155 trades at the live 0.11 coefficient -192.44 · zero fee -94.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 269/600 · 10s 249/600 · 20s 212/600 · 30s 155/600
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 376 runs, stalls over 5s 33/620307 loops, longest BTC price gap 21.8s · checks with no market quote 606/19538 (book fallback used 7495) · bad close samples 78 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 155/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 155/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 366/599 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 155 tickets at every delay (right 65/155): 5s -218.17 · 10s -225.96 · 20s -213.28 · 30s -179.11. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 114, of which right 80/114. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

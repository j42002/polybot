---
polybot_auto: true
updated: 2026-12-16 18:32 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **202 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-16 18:23 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5661 settled rounds observed · 787 alerts (771 delivered) · **202 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 123/5407 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 516
2. **Model vs market accuracy (Brier, lower is better):** model 0.1547 vs market 0.1585 on 5661 rounds -> model sharper
3. **Simulated profit after fees:** -104.07 on 202 trades of $10 · win rate 45% vs break-even 45%, 95% range per trade -2.16 to +1.13
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 202 trades at the live 0.11 coefficient -121.46 · zero fee +5.98. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 380/771 · 10s 347/771 · 20s 295/771 · 30s 202/771
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 539 runs, stalls over 5s 53/889201 loops, longest BTC price gap 21.8s · checks with no market quote 1200/27788 (book fallback used 10599) · bad close samples 113 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 202/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 202/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 474/770 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 202 tickets at every delay (right 90/202): 5s -172.06 · 10s -178.25 · 20s -171.84 · 30s -104.07. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 178, of which right 124/178. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

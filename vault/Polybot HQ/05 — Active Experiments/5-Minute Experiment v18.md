---
polybot_auto: true
updated: 2026-12-19 23:21 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **224 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-19 23:20 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6472 settled rounds observed · 859 alerts (843 delivered) · **224 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 138/6181 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 630
2. **Model vs market accuracy (Brier, lower is better):** model 0.1538 vs market 0.1574 on 6472 rounds -> model sharper
3. **Simulated profit after fees:** -182.34 on 224 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.38 to +0.76
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 224 trades at the live 0.11 coefficient -201.67 · zero fee -59.94. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 422/843 · 10s 380/843 · 20s 319/843 · 30s 224/843
5. **Max drawdown:** -263.51
6. **Loop health and missing data:** 620 runs, stalls over 5s 60/1022837 loops, longest BTC price gap 1162.7s · checks with no market quote 2269/31798 (book fallback used 11172) · bad close samples 143 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 224/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 224/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 517/842 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 224 tickets at every delay (right 96/224): 5s -268.76 · 10s -274.37 · 20s -267.98 · 30s -182.34. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 198, of which right 137/198. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

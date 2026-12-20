---
polybot_auto: true
updated: 2026-12-20 05:38 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **226 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-20 05:02 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6534 settled rounds observed · 866 alerts (850 delivered) · **226 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 140/6238 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 639
2. **Model vs market accuracy (Brier, lower is better):** model 0.1539 vs market 0.1574 on 6534 rounds -> model sharper
3. **Simulated profit after fees:** -203.45 on 226 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.46 to +0.66
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 226 trades at the live 0.11 coefficient -222.95 · zero fee -79.94. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 425/850 · 10s 382/850 · 20s 321/850 · 30s 226/850
5. **Max drawdown:** -263.51
6. **Loop health and missing data:** 626 runs, stalls over 5s 61/1032734 loops, longest BTC price gap 1162.7s · checks with no market quote 2358/32109 (book fallback used 11208) · bad close samples 146 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 226/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 226/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 521/849 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 226 tickets at every delay (right 96/226): 5s -289.84 · 10s -295.48 · 20s -289.09 · 30s -203.45. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 199, of which right 138/199. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

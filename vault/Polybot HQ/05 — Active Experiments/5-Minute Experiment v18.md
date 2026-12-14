---
polybot_auto: true
updated: 2026-12-14 05:53 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **191 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-14 05:39 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4993 settled rounds observed · 731 alerts (717 delivered) · **191 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 115/4776 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 443
2. **Model vs market accuracy (Brier, lower is better):** model 0.1545 vs market 0.1584 on 4993 rounds -> model sharper
3. **Simulated profit after fees:** -115.65 on 191 trades of $10 · win rate 45% vs break-even 45%, 95% range per trade -2.28 to +1.07
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 191 trades at the live 0.11 coefficient -132.04 · zero fee -11.90. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 342/717 · 10s 315/717 · 20s 270/717 · 30s 191/717
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 475 runs, stalls over 5s 47/783619 loops, longest BTC price gap 21.8s · checks with no market quote 1179/24544 (book fallback used 9134) · bad close samples 99 · undelivered alerts 14 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 191/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 191/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 437/716 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 191 tickets at every delay (right 85/191): 5s -171.83 · 10s -177.98 · 20s -171.57 · 30s -115.65. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 151, of which right 102/151. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

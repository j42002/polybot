---
polybot_auto: true
updated: 2026-12-16 21:23 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **203 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-16 21:14 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5694 settled rounds observed · 790 alerts (774 delivered) · **203 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 124/5438 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 518
2. **Model vs market accuracy (Brier, lower is better):** model 0.1548 vs market 0.1585 on 5694 rounds -> model sharper
3. **Simulated profit after fees:** -114.66 on 203 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.21 to +1.08
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 203 trades at the live 0.11 coefficient -132.14 · zero fee -4.02. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 382/774 · 10s 349/774 · 20s 296/774 · 30s 203/774
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 542 runs, stalls over 5s 53/894151 loops, longest BTC price gap 21.8s · checks with no market quote 1200/27947 (book fallback used 10657) · bad close samples 114 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 203/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 203/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 476/773 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 203 tickets at every delay (right 90/203): 5s -182.67 · 10s -188.84 · 20s -182.43 · 30s -114.66. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 179, of which right 125/179. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

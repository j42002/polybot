---
polybot_auto: true
updated: 2026-12-21 23:27 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **239 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-21 23:26 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7004 settled rounds observed · 937 alerts (918 delivered) · **239 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 146/6687 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 674
2. **Model vs market accuracy (Brier, lower is better):** model 0.1540 vs market 0.1576 on 7004 rounds -> model sharper
3. **Simulated profit after fees:** -261.70 on 239 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.60 to +0.41
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 239 trades at the live 0.11 coefficient -282.20 · zero fee -132.02. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 451/918 · 10s 399/918 · 20s 335/918 · 30s 239/918
5. **Max drawdown:** -309.83
6. **Loop health and missing data:** 670 runs, stalls over 5s 65/1105317 loops, longest BTC price gap 1162.7s · checks with no market quote 2696/34413 (book fallback used 11896) · bad close samples 153 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 239/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 239/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 564/917 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 239 tickets at every delay (right 100/239): 5s -357.86 · 10s -363.49 · 20s -349.65 · 30s -261.70. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 212, of which right 144/212. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

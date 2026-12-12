---
polybot_auto: true
updated: 2026-12-12 02:26 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **164 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-12 02:25 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4432 settled rounds observed · 656 alerts (646 delivered) · **164 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 97/4237 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 388
2. **Model vs market accuracy (Brier, lower is better):** model 0.1539 vs market 0.1582 on 4432 rounds -> model sharper
3. **Simulated profit after fees:** -156.55 on 164 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.76 to +0.85
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 164 trades at the live 0.11 coefficient -170.68 · zero fee -67.21. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 287/646 · 10s 266/646 · 20s 227/646 · 30s 164/646
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 421 runs, stalls over 5s 39/694542 loops, longest BTC price gap 21.8s · checks with no market quote 1021/21776 (book fallback used 8108) · bad close samples 90 · undelivered alerts 10 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 164/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 164/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 394/645 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 164 tickets at every delay (right 70/164): 5s -192.09 · 10s -199.88 · 20s -190.55 · 30s -156.55. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 123, of which right 86/123. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

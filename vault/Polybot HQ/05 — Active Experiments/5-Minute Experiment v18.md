---
polybot_auto: true
updated: 2026-12-12 22:43 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **178 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-12 22:20 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4645 settled rounds observed · 689 alerts (679 delivered) · **178 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 108/4443 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 413
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1586 on 4645 rounds -> model sharper
3. **Simulated profit after fees:** -128.90 on 178 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.46 to +1.01
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 178 trades at the live 0.11 coefficient -144.17 · zero fee -32.35. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 313/679 · 10s 290/679 · 20s 247/679 · 30s 178/679
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 442 runs, stalls over 5s 40/729190 loops, longest BTC price gap 21.8s · checks with no market quote 1084/22825 (book fallback used 8507) · bad close samples 92 · undelivered alerts 10 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 178/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 178/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 415/678 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 178 tickets at every delay (right 78/178): 5s -177.67 · 10s -183.80 · 20s -175.40 · 30s -128.90. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 135, of which right 92/135. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

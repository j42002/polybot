---
polybot_auto: true
updated: 2026-12-16 15:33 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **201 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-16 15:32 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5628 settled rounds observed · 785 alerts (769 delivered) · **201 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 121/5375 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 515
2. **Model vs market accuracy (Brier, lower is better):** model 0.1546 vs market 0.1583 on 5628 rounds -> model sharper
3. **Simulated profit after fees:** -136.82 on 201 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.30 to +0.94
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 201 trades at the live 0.11 coefficient -154.09 · zero fee -27.50. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 379/769 · 10s 346/769 · 20s 294/769 · 30s 201/769
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 536 runs, stalls over 5s 53/884251 loops, longest BTC price gap 21.8s · checks with no market quote 1199/27631 (book fallback used 10521) · bad close samples 113 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 201/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 201/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 472/768 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 201 tickets at every delay (right 89/201): 5s -190.01 · 10s -196.20 · 20s -189.79 · 30s -136.82. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 178, of which right 124/178. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

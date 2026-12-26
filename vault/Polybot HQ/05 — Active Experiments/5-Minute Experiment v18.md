---
polybot_auto: true
updated: 2026-12-26 17:50 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **276 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-26 17:38 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8242 settled rounds observed · 1114 alerts (1086 delivered) · **276 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 163/7866 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 814
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1573 on 8242 rounds -> model sharper
3. **Simulated profit after fees:** -311.10 on 276 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.53 to +0.27
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 276 trades at the live 0.11 coefficient -334.52 · zero fee -163.05. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 544/1086 · 10s 475/1086 · 20s 377/1086 · 30s 276/1086
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 790 runs, stalls over 5s 84/1303262 loops, longest BTC price gap 1162.7s · checks with no market quote 3628/40511 (book fallback used 13958) · bad close samples 178 · undelivered alerts 28 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 276/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 276/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 669/1085 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 276 tickets at every delay (right 115/276): 5s -399.64 · 10s -406.02 · 20s -399.08 · 30s -311.10. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 268, of which right 183/268. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

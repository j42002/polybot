---
polybot_auto: true
updated: 2026-12-17 16:13 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **210 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-17 16:13 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5883 settled rounds observed · 814 alerts (798 delivered) · **210 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 125/5616 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 559
2. **Model vs market accuracy (Brier, lower is better):** model 0.1548 vs market 0.1586 on 5883 rounds -> model sharper
3. **Simulated profit after fees:** -145.52 on 210 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.30 to +0.91
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 210 trades at the live 0.11 coefficient -163.62 · zero fee -30.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 397/798 · 10s 359/798 · 20s 304/798 · 30s 210/798
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 562 runs, stalls over 5s 54/927150 loops, longest BTC price gap 21.8s · checks with no market quote 1354/28877 (book fallback used 10871) · bad close samples 119 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 210/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 210/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 490/797 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 210 tickets at every delay (right 92/210): 5s -214.89 · 10s -221.06 · 20s -214.65 · 30s -145.52. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 187, of which right 130/187. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

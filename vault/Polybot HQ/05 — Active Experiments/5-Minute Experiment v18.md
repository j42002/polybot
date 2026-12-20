---
polybot_auto: true
updated: 2026-12-20 12:51 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **227 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-20 12:39 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6619 settled rounds observed · 877 alerts (859 delivered) · **227 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 141/6321 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 644
2. **Model vs market accuracy (Brier, lower is better):** model 0.1538 vs market 0.1573 on 6619 rounds -> model sharper
3. **Simulated profit after fees:** -213.98 on 227 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.50 to +0.61
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 227 trades at the live 0.11 coefficient -233.57 · zero fee -89.94. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 429/859 · 10s 384/859 · 20s 322/859 · 30s 227/859
5. **Max drawdown:** -263.51
6. **Loop health and missing data:** 634 runs, stalls over 5s 63/1045925 loops, longest BTC price gap 1162.7s · checks with no market quote 2491/32529 (book fallback used 11256) · bad close samples 147 · undelivered alerts 18 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 227/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 227/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 527/858 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 227 tickets at every delay (right 96/227): 5s -300.37 · 10s -306.01 · 20s -299.62 · 30s -213.98. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 202, of which right 140/202. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

---
polybot_auto: true
updated: 2026-12-27 00:15 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **279 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-26 23:21 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8303 settled rounds observed · 1121 alerts (1093 delivered) · **279 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 165/7927 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 819
2. **Model vs market accuracy (Brier, lower is better):** model 0.1537 vs market 0.1573 on 8303 rounds -> model sharper
3. **Simulated profit after fees:** -296.98 on 279 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.46 to +0.33
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 279 trades at the live 0.11 coefficient -320.67 · zero fee -147.22. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 549/1093 · 10s 479/1093 · 20s 380/1093 · 30s 279/1093
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 796 runs, stalls over 5s 84/1313162 loops, longest BTC price gap 1162.7s · checks with no market quote 3736/40823 (book fallback used 14005) · bad close samples 179 · undelivered alerts 28 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 279/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 279/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 672/1092 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 279 tickets at every delay (right 117/279): 5s -385.31 · 10s -391.69 · 20s -384.75 · 30s -296.98. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 270, of which right 184/270. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

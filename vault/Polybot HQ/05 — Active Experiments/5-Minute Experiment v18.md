---
polybot_auto: true
updated: 2026-12-31 01:11 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **307 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-31 01:10 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9367 settled rounds observed · 1218 alerts (1184 delivered) · **307 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 182/8947 valid rounds (2.0%) where Coinbase points at the wrong winner · missing 919
2. **Model vs market accuracy (Brier, lower is better):** model 0.1534 vs market 0.1572 on 9367 rounds -> model sharper
3. **Simulated profit after fees:** -341.70 on 307 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.44 to +0.21
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 307 trades at the live 0.11 coefficient -367.82 · zero fee -176.49. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 613/1184 · 10s 536/1184 · 20s 413/1184 · 30s 307/1184
5. **Max drawdown:** -393.37
6. **Loop health and missing data:** 898 runs, stalls over 5s 95/1481424 loops, longest BTC price gap 1162.7s · checks with no market quote 5297/46099 (book fallback used 14803) · bad close samples 196 · undelivered alerts 34 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 307/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 307/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 723/1183 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 307 tickets at every delay (right 128/307): 5s -429.12 · 10s -437.60 · 20s -425.36 · 30s -341.70. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 306, of which right 207/306. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

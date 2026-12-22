---
polybot_auto: true
updated: 2026-12-22 11:49 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **247 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-22 11:48 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7132 settled rounds observed · 960 alerts (941 delivered) · **247 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 147/6807 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 697
2. **Model vs market accuracy (Brier, lower is better):** model 0.1539 vs market 0.1577 on 7132 rounds -> model sharper
3. **Simulated profit after fees:** -305.58 on 247 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.71 to +0.24
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 247 trades at the live 0.11 coefficient -326.76 · zero fee -171.52. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 468/941 · 10s 409/941 · 20s 343/941 · 30s 247/941
5. **Max drawdown:** -353.71
6. **Loop health and missing data:** 683 runs, stalls over 5s 66/1126763 loops, longest BTC price gap 1162.7s · checks with no market quote 2767/35042 (book fallback used 12095) · bad close samples 157 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 247/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 247/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 576/940 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 247 tickets at every delay (right 102/247): 5s -400.37 · 10s -407.41 · 20s -393.53 · 30s -305.58. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 221, of which right 150/221. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

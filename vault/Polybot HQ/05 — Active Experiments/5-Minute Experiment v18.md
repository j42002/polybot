---
polybot_auto: true
updated: 2027-01-02 00:08 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **328 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2027-01-01 23:50 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9874 settled rounds observed · 1281 alerts (1244 delivered) · **328 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 199/9434 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 971
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1569 on 9874 rounds -> model sharper
3. **Simulated profit after fees:** -313.51 on 328 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.24 to +0.33
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 328 trades at the live 0.11 coefficient -341.38 · zero fee -137.19. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 654/1244 · 10s 572/1244 · 20s 435/1244 · 30s 328/1244
5. **Max drawdown:** -447.03
6. **Loop health and missing data:** 947 runs, stalls over 5s 99/1562260 loops, longest BTC price gap 1162.7s · checks with no market quote 5911/48608 (book fallback used 15304) · bad close samples 204 · undelivered alerts 37 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 328/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 328/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 757/1243 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 328 tickets at every delay (right 139/328): 5s -399.22 · 10s -409.06 · 20s -399.33 · 30s -313.51. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 326, of which right 218/326. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

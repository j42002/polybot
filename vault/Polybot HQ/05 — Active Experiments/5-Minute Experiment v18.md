---
polybot_auto: true
updated: 2027-01-02 07:28 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **331 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2027-01-02 07:27 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9957 settled rounds observed · 1287 alerts (1249 delivered) · **331 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 200/9515 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 978
2. **Model vs market accuracy (Brier, lower is better):** model 0.1533 vs market 0.1566 on 9957 rounds -> model sharper
3. **Simulated profit after fees:** -318.93 on 331 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.24 to +0.31
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 331 trades at the live 0.11 coefficient -347.09 · zero fee -140.87. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 658/1249 · 10s 575/1249 · 20s 438/1249 · 30s 331/1249
5. **Max drawdown:** -447.03
6. **Loop health and missing data:** 955 runs, stalls over 5s 100/1575456 loops, longest BTC price gap 1162.7s · checks with no market quote 6044/49025 (book fallback used 15338) · bad close samples 205 · undelivered alerts 38 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 331/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 331/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 760/1248 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 331 tickets at every delay (right 140/331): 5s -402.36 · 10s -412.20 · 20s -404.69 · 30s -318.93. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 327, of which right 219/327. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

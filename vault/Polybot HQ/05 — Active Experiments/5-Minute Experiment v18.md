---
polybot_auto: true
updated: 2027-01-01 02:54 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **319 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2027-01-01 02:54 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9643 settled rounds observed · 1256 alerts (1220 delivered) · **319 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 193/9211 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 952
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1570 on 9643 rounds -> model sharper
3. **Simulated profit after fees:** -374.59 on 319 trades of $10 · win rate 41% vs break-even 46%, 95% range per trade -2.47 to +0.12
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 319 trades at the live 0.11 coefficient -401.75 · zero fee -202.86. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 637/1220 · 10s 558/1220 · 20s 425/1220 · 30s 319/1220
5. **Max drawdown:** -447.03
6. **Loop health and missing data:** 925 runs, stalls over 5s 98/1525964 loops, longest BTC price gap 1162.7s · checks with no market quote 5602/47456 (book fallback used 15074) · bad close samples 200 · undelivered alerts 36 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 319/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 319/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 741/1219 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 319 tickets at every delay (right 132/319): 5s -464.71 · 10s -474.55 · 20s -461.91 · 30s -374.59. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 318, of which right 213/318. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

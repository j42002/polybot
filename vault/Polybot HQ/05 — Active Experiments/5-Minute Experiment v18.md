---
polybot_auto: true
updated: 2026-12-25 10:13 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **270 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-25 10:13 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7891 settled rounds observed · 1078 alerts (1054 delivered) · **270 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 156/7533 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 785
2. **Model vs market accuracy (Brier, lower is better):** model 0.1537 vs market 0.1576 on 7891 rounds -> model sharper
3. **Simulated profit after fees:** -308.52 on 270 trades of $10 · win rate 41% vs break-even 46%, 95% range per trade -2.56 to +0.28
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 270 trades at the live 0.11 coefficient -331.50 · zero fee -163.15. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 523/1054 · 10s 457/1054 · 20s 367/1054 · 30s 270/1054
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 757 runs, stalls over 5s 78/1248830 loops, longest BTC price gap 1162.7s · checks with no market quote 3282/38791 (book fallback used 13495) · bad close samples 172 · undelivered alerts 24 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 270/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 270/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 647/1052 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 270 tickets at every delay (right 112/270): 5s -398.89 · 10s -405.27 · 20s -396.47 · 30s -308.52. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 252, of which right 172/252. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

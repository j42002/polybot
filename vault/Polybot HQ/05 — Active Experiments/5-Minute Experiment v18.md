---
polybot_auto: true
updated: 2026-12-15 08:13 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **193 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-15 08:13 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5294 settled rounds observed · 752 alerts (737 delivered) · **193 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 119/5060 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 467
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1582 on 5294 rounds -> model sharper
3. **Simulated profit after fees:** -136.83 on 193 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.37 to +0.95
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 193 trades at the live 0.11 coefficient -153.41 · zero fee -31.90. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 355/737 · 10s 325/737 · 20s 279/737 · 30s 193/737
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 503 runs, stalls over 5s 50/829810 loops, longest BTC price gap 21.8s · checks with no market quote 1198/26006 (book fallback used 9779) · bad close samples 106 · undelivered alerts 15 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 193/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 193/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 450/736 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 193 tickets at every delay (right 85/193): 5s -192.98 · 10s -199.17 · 20s -192.76 · 30s -136.83. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 162, of which right 111/162. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

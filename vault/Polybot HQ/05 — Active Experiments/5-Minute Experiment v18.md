---
polybot_auto: true
updated: 2026-12-09 11:50 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **146 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-09 11:49 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3765 settled rounds observed · 560 alerts (552 delivered) · **146 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 92/3597 valid rounds (2.6%) where Coinbase points at the wrong winner · missing 302
2. **Model vs market accuracy (Brier, lower is better):** model 0.1542 vs market 0.1579 on 3765 rounds -> model sharper
3. **Simulated profit after fees:** -167.23 on 146 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.06 to +0.77
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 146 trades at the live 0.11 coefficient -179.78 · zero fee -87.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 255/552 · 10s 237/552 · 20s 200/552 · 30s 146/552
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 355 runs, stalls over 5s 33/585658 loops, longest BTC price gap 21.8s · checks with no market quote 582/18442 (book fallback used 7072) · bad close samples 75 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 146/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 146/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 336/551 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 146 tickets at every delay (right 61/146): 5s -204.43 · 10s -210.89 · 20s -196.83 · 30s -167.23. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 109, of which right 77/109. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

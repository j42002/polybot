---
polybot_auto: true
updated: 2026-12-24 20:24 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **264 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-24 19:56 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7729 settled rounds observed · 1051 alerts (1027 delivered) · **264 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 154/7381 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 772
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1573 on 7729 rounds -> model sharper
3. **Simulated profit after fees:** -282.79 on 264 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.51 to +0.37
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 264 trades at the live 0.11 coefficient -305.40 · zero fee -139.86. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 509/1027 · 10s 444/1027 · 20s 361/1027 · 30s 264/1027
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 742 runs, stalls over 5s 78/1224080 loops, longest BTC price gap 1162.7s · checks with no market quote 3277/38006 (book fallback used 13107) · bad close samples 168 · undelivered alerts 24 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 264/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 264/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 631/1026 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 264 tickets at every delay (right 110/264): 5s -374.22 · 10s -380.62 · 20s -370.74 · 30s -282.79. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 245, of which right 167/245. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

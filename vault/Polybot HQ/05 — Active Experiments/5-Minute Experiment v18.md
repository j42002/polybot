---
polybot_auto: true
updated: 2026-12-26 07:11 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **274 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-26 07:10 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8127 settled rounds observed · 1110 alerts (1083 delivered) · **274 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 160/7757 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 803
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1574 on 8127 rounds -> model sharper
3. **Simulated profit after fees:** -290.08 on 274 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.46 to +0.35
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 274 trades at the live 0.11 coefficient -313.33 · zero fee -143.05. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 541/1083 · 10s 472/1083 · 20s 375/1083 · 30s 274/1083
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 779 runs, stalls over 5s 83/1285116 loops, longest BTC price gap 1162.7s · checks with no market quote 3408/39942 (book fallback used 13903) · bad close samples 176 · undelivered alerts 27 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 274/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 274/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 668/1082 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 274 tickets at every delay (right 115/274): 5s -378.63 · 10s -385.01 · 20s -378.06 · 30s -290.08. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 267, of which right 182/267. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

---
polybot_auto: true
updated: 2026-12-05 08:25 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **117 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-05 08:14 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2653 settled rounds observed · 409 alerts (403 delivered) · **117 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 81/2563 valid rounds (3.2%) where Coinbase points at the wrong winner · missing 183
2. **Model vs market accuracy (Brier, lower is better):** model 0.1557 vs market 0.1586 on 2653 rounds -> model sharper
3. **Simulated profit after fees:** -157.26 on 117 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.43 to +0.74
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 117 trades at the live 0.11 coefficient -167.26 · zero fee -94.01. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 198/403 · 10s 188/403 · 20s 161/403 · 30s 117/403
5. **Max drawdown:** -213.47
6. **Loop health and missing data:** 250 runs, stalls over 5s 20/412436 loops, longest BTC price gap 21.8s · checks with no market quote 386/12963 (book fallback used 5199) · bad close samples 53 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 117/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 117/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 241/403 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 117 tickets at every delay (right 49/117): 5s -168.84 · 10s -174.08 · 20s -163.70 · 30s -157.26. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 81, of which right 56/81. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

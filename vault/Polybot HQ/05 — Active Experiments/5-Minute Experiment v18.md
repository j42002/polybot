---
polybot_auto: true
updated: 2026-11-29 07:47 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **53 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-11-29 07:30 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1012 settled rounds observed · 181 alerts (176 delivered) · **53 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 40/987 valid rounds (4.1%) where Coinbase points at the wrong winner · missing 57
2. **Model vs market accuracy (Brier, lower is better):** model 0.1592 vs market 0.1621 on 1012 rounds -> model sharper
3. **Simulated profit after fees:** -15.93 on 53 trades of $10 · win rate 47% vs break-even 48%, 95% range per trade -3.42 to +2.81
4. **Quote available at simulated tap (size not verified):** 5s 71/176 · 10s 69/176 · 20s 62/176 · 30s 54/176
5. **Max drawdown:** -64.06
6. **Loop health and missing data:** 95 runs, stalls over 5s 18/156699 loops, longest BTC price gap 21.8s · checks with no market quote 110/4965 (book fallback used 2014) · bad close samples 24 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 53/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 53/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 106/175 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 53 tickets at every delay (right 25/53): 5s -24.05 · 10s -26.21 · 20s -13.74 · 30s -15.93. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 17, of which right 12/17. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

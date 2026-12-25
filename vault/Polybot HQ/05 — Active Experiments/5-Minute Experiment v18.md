---
polybot_auto: true
updated: 2026-12-25 00:28 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **266 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-24 23:45 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7773 settled rounds observed · 1063 alerts (1039 delivered) · **266 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 154/7423 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 774
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1574 on 7773 rounds -> model sharper
3. **Simulated profit after fees:** -281.52 on 266 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.49 to +0.38
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 266 trades at the live 0.11 coefficient -304.27 · zero fee -137.64. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 513/1039 · 10s 447/1039 · 20s 363/1039 · 30s 266/1039
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 746 runs, stalls over 5s 78/1230680 loops, longest BTC price gap 1162.7s · checks with no market quote 3277/38218 (book fallback used 13222) · bad close samples 169 · undelivered alerts 24 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 266/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 266/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 639/1038 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 266 tickets at every delay (right 111/266): 5s -372.95 · 10s -379.35 · 20s -369.47 · 30s -281.52. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 247, of which right 168/247. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

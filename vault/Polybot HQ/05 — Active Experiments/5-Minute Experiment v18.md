---
polybot_auto: true
updated: 2026-12-28 12:25 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **286 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-28 11:32 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8690 settled rounds observed · 1148 alerts (1120 delivered) · **286 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 171/8299 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 864
2. **Model vs market accuracy (Brier, lower is better):** model 0.1537 vs market 0.1573 on 8690 rounds -> model sharper
3. **Simulated profit after fees:** -308.82 on 286 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.46 to +0.30
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 286 trades at the live 0.11 coefficient -333.16 · zero fee -154.95. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 570/1120 · 10s 498/1120 · 20s 390/1120 · 30s 286/1120
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 834 runs, stalls over 5s 86/1375856 loops, longest BTC price gap 1162.7s · checks with no market quote 4395/42758 (book fallback used 14158) · bad close samples 185 · undelivered alerts 28 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 286/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 286/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 688/1119 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 286 tickets at every delay (right 119/286): 5s -407.30 · 10s -413.92 · 20s -396.59 · 30s -308.82. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 284, of which right 194/284. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

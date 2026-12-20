---
polybot_auto: true
updated: 2026-12-20 02:11 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **225 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-20 02:11 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6501 settled rounds observed · 864 alerts (848 delivered) · **225 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 139/6209 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 635
2. **Model vs market accuracy (Brier, lower is better):** model 0.1538 vs market 0.1573 on 6501 rounds -> model sharper
3. **Simulated profit after fees:** -192.85 on 225 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.42 to +0.71
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 225 trades at the live 0.11 coefficient -212.26 · zero fee -69.94. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 424/848 · 10s 381/848 · 20s 320/848 · 30s 225/848
5. **Max drawdown:** -263.51
6. **Loop health and missing data:** 623 runs, stalls over 5s 60/1027787 loops, longest BTC price gap 1162.7s · checks with no market quote 2310/31951 (book fallback used 11189) · bad close samples 144 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 225/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 225/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 520/847 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 225 tickets at every delay (right 96/225): 5s -279.30 · 10s -284.88 · 20s -278.49 · 30s -192.85. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 199, of which right 138/199. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

---
polybot_auto: true
updated: 2026-12-19 17:46 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **220 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-19 17:38 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6409 settled rounds observed · 852 alerts (836 delivered) · **220 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 130/6120 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 625
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1573 on 6409 rounds -> model sharper
3. **Simulated profit after fees:** -198.95 on 220 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.47 to +0.66
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 220 trades at the live 0.11 coefficient -217.93 · zero fee -78.85. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 416/836 · 10s 374/836 · 20s 314/836 · 30s 220/836
5. **Max drawdown:** -263.51
6. **Loop health and missing data:** 614 runs, stalls over 5s 60/1012937 loops, longest BTC price gap 1162.7s · checks with no market quote 2171/31485 (book fallback used 11134) · bad close samples 142 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 220/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 220/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 513/835 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 220 tickets at every delay (right 94/220): 5s -268.97 · 10s -274.54 · 20s -268.08 · 30s -198.95. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 196, of which right 136/196. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

---
polybot_auto: true
updated: 2026-12-29 23:55 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **297 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-29 23:26 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9082 settled rounds observed · 1181 alerts (1149 delivered) · **297 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 178/8672 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 897
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1574 on 9082 rounds -> model sharper
3. **Simulated profit after fees:** -337.49 on 297 trades of $10 · win rate 41% vs break-even 46%, 95% range per trade -2.49 to +0.22
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 297 trades at the live 0.11 coefficient -362.72 · zero fee -177.94. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 589/1149 · 10s 516/1149 · 20s 403/1149 · 30s 297/1149
5. **Max drawdown:** -393.37
6. **Loop health and missing data:** 871 runs, stalls over 5s 92/1436887 loops, longest BTC price gap 1162.7s · checks with no market quote 5004/44687 (book fallback used 14481) · bad close samples 192 · undelivered alerts 32 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 297/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 297/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 702/1148 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 297 tickets at every delay (right 123/297): 5s -432.43 · 10s -439.05 · 20s -425.15 · 30s -337.49. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 292, of which right 199/292. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

---
polybot_auto: true
updated: 2026-12-29 18:41 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **295 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-29 18:40 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9029 settled rounds observed · 1178 alerts (1146 delivered) · **295 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 178/8621 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 893
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1573 on 9029 rounds -> model sharper
3. **Simulated profit after fees:** -334.85 on 295 trades of $10 · win rate 41% vs break-even 46%, 95% range per trade -2.49 to +0.22
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 295 trades at the live 0.11 coefficient -359.96 · zero fee -176.12. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 587/1146 · 10s 514/1146 · 20s 401/1146 · 30s 295/1146
5. **Max drawdown:** -390.57
6. **Loop health and missing data:** 866 runs, stalls over 5s 92/1428637 loops, longest BTC price gap 1162.7s · checks with no market quote 4910/44425 (book fallback used 14464) · bad close samples 191 · undelivered alerts 32 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 295/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 295/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 701/1145 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 295 tickets at every delay (right 122/295): 5s -433.74 · 10s -440.36 · 20s -422.51 · 30s -334.85. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 292, of which right 199/292. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

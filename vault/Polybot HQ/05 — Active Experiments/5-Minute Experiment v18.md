---
polybot_auto: true
updated: 2026-12-22 02:51 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **240 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-22 02:17 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7026 settled rounds observed · 941 alerts (922 delivered) · **240 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 146/6708 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 686
2. **Model vs market accuracy (Brier, lower is better):** model 0.1539 vs market 0.1576 on 7026 rounds -> model sharper
3. **Simulated profit after fees:** -272.30 on 240 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.64 to +0.37
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 240 trades at the live 0.11 coefficient -292.89 · zero fee -142.02. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 455/922 · 10s 400/922 · 20s 336/922 · 30s 240/922
5. **Max drawdown:** -320.43
6. **Loop health and missing data:** 673 runs, stalls over 5s 65/1110267 loops, longest BTC price gap 1162.7s · checks with no market quote 2696/34520 (book fallback used 11930) · bad close samples 154 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 240/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 240/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 565/921 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 240 tickets at every delay (right 100/240): 5s -368.47 · 10s -374.09 · 20s -360.25 · 30s -272.30. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 215, of which right 145/215. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

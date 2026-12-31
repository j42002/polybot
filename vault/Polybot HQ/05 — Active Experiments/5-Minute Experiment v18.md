---
polybot_auto: true
updated: 2026-12-31 23:05 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **310 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-31 23:05 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9600 settled rounds observed · 1243 alerts (1208 delivered) · **310 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 185/9170 valid rounds (2.0%) where Coinbase points at the wrong winner · missing 949
2. **Model vs market accuracy (Brier, lower is better):** model 0.1531 vs market 0.1569 on 9600 rounds -> model sharper
3. **Simulated profit after fees:** -346.10 on 310 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.44 to +0.20
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 310 trades at the live 0.11 coefficient -372.45 · zero fee -179.46. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 625/1208 · 10s 547/1208 · 20s 416/1208 · 30s 310/1208
5. **Max drawdown:** -394.23
6. **Loop health and missing data:** 921 runs, stalls over 5s 97/1519368 loops, longest BTC price gap 1162.7s · checks with no market quote 5574/47248 (book fallback used 15019) · bad close samples 200 · undelivered alerts 35 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 310/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 310/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 736/1207 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 310 tickets at every delay (right 129/310): 5s -437.75 · 10s -446.19 · 20s -433.99 · 30s -346.10. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 315, of which right 211/315. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

---
polybot_auto: true
updated: 2027-01-02 15:04 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **333 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2027-01-02 15:04 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 10042 settled rounds observed · 1297 alerts (1259 delivered) · **333 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 201/9596 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 984
2. **Model vs market accuracy (Brier, lower is better):** model 0.1532 vs market 0.1566 on 10042 rounds -> model sharper
3. **Simulated profit after fees:** -287.10 on 333 trades of $10 · win rate 43% vs break-even 46%, 95% range per trade -2.14 to +0.42
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 333 trades at the live 0.11 coefficient -315.44 · zero fee -107.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 664/1259 · 10s 580/1259 · 20s 440/1259 · 30s 333/1259
5. **Max drawdown:** -447.03
6. **Loop health and missing data:** 963 runs, stalls over 5s 100/1588656 loops, longest BTC price gap 1162.7s · checks with no market quote 6135/49443 (book fallback used 15414) · bad close samples 206 · undelivered alerts 38 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 333/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 333/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 770/1258 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 333 tickets at every delay (right 142/333): 5s -375.22 · 10s -385.06 · 20s -379.03 · 30s -287.10. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 331, of which right 223/331. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

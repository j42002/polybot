---
polybot_auto: true
updated: 2026-12-02 11:11 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **99 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-02 11:10 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1889 settled rounds observed · 314 alerts (308 delivered) · **99 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 67/1839 valid rounds (3.6%) where Coinbase points at the wrong winner · missing 104
2. **Model vs market accuracy (Brier, lower is better):** model 0.1556 vs market 0.1572 on 1889 rounds -> model sharper
3. **Simulated profit after fees:** -135.99 on 99 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.66 to +0.91
4. **Quote available at simulated tap (size not verified):** 5s 153/308 · 10s 144/308 · 20s 130/308 · 30s 99/308
5. **Max drawdown:** -184.12
6. **Loop health and missing data:** 177 runs, stalls over 5s 20/291986 loops, longest BTC price gap 21.8s · checks with no market quote 219/9241 (book fallback used 3828) · bad close samples 41 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 99/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 99/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 183/308 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 99 tickets at every delay (right 41/99): 5s -154.02 · 10s -156.00 · 20s -148.82 · 30s -135.99. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 54, of which right 34/54. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

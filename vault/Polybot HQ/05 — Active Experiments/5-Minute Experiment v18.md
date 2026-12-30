---
polybot_auto: true
updated: 2026-12-30 05:09 UTC
tags: [experiment, experiment/5m, status/running]
---
# ⏱️ 5-Minute Experiment (v18, frozen)

> [!success] Running · paper only · model frozen
> Progress **301 / 300** separate settled simulated trades. Nothing is judged before 300.

## What it tests
Polymarket US *BTC Up or Down 5 min*: does the frozen model's win chance beat the ask (6-15% edge after fees)?

## Frozen settings
- Model `rw-m1.4-c0.88-b15` (sigma x1.4, cap 0.88, basis sd 15). `MODEL_FROZEN = True`.
- Experiment rows start at agent v18. Older versions had measurement bugs and are excluded.
- Only FILLABLE quotes count as trades. Break-even includes the 0.095 taker fee.

## Latest numbers (2026-12-30 05:09 UTC)
Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9147 settled rounds observed · 1191 alerts (1158 delivered) · **301 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 179/8734 valid rounds (2.0%) where Coinbase points at the wrong winner · missing 901
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1573 on 9147 rounds -> model sharper
3. **Simulated profit after fees:** -319.30 on 301 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.40 to +0.28
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 301 trades at the live 0.11 coefficient -344.84 · zero fee -157.73. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 595/1158 · 10s 521/1158 · 20s 407/1158 · 30s 301/1158
5. **Max drawdown:** -393.37
6. **Loop health and missing data:** 877 runs, stalls over 5s 94/1446779 loops, longest BTC price gap 1162.7s · checks with no market quote 5065/45001 (book fallback used 14534) · bad close samples 192 · undelivered alerts 33 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 301/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 301/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 708/1157 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 301 tickets at every delay (right 126/301): 5s -410.60 · 10s -417.22 · 20s -404.74 · 30s -319.30. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 294, of which right 200/294. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

Full report: [[5-Minute Research Report]] · Calibration and checks: [[Team Checks (latest)]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

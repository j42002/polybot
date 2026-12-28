---
polybot_auto: true
updated: 2026-12-28 20:07 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-28 20:06 UTC | 43498 checkpoints logged | 38776 graded | 8832 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8784 settled rounds observed · 1150 alerts (1122 delivered) · **287 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 174/8389 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 872
2. **Model vs market accuracy (Brier, lower is better):** model 0.1538 vs market 0.1574 on 8784 rounds -> model sharper
3. **Simulated profit after fees:** -319.55 on 287 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.49 to +0.27
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 287 trades at the live 0.11 coefficient -344.01 · zero fee -164.95. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 571/1122 · 10s 499/1122 · 20s 391/1122 · 30s 287/1122
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 843 runs, stalls over 5s 86/1390706 loops, longest BTC price gap 1162.7s · checks with no market quote 4611/43226 (book fallback used 14218) · bad close samples 187 · undelivered alerts 28 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 287/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 287/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 688/1121 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 287 tickets at every delay (right 119/287): 5s -417.92 · 10s -424.54 · 20s -407.21 · 30s -319.55. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 284, of which right 194/284. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6944 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6896 | 66.0% | 65.3% | +0.006 | -0.005 to +0.017 | $+415.14 | NO EDGE |
| Lean (bet the side BTC is on now) | 6907 | 67.9% | 67.6% | +0.003 | -0.008 to +0.014 | $+210.16 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3397 | 45.1% | 38.6% | +0.065 | +0.050 to +0.080 | $+2205.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1350 | 64.0% | 50.8% | +0.132 | +0.107 to +0.157 | $+1782.19 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2100 -> **model is sharper**

## 3:30 left (7409 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7346 | 65.9% | 64.3% | +0.016 | +0.006 to +0.026 | $+1177.28 | PASSES |
| Lean (bet the side BTC is on now) | 7361 | 72.4% | 71.7% | +0.007 | -0.003 to +0.017 | $+530.32 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4163 | 38.3% | 33.4% | +0.049 | +0.036 to +0.062 | $+2046.21 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 836 | 62.6% | 50.9% | +0.117 | +0.085 to +0.149 | $+978.56 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1845 vs market 0.1889 -> **model is sharper**

## 3:00 left (7620 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7524 | 66.1% | 63.5% | +0.026 | +0.016 to +0.035 | $+1927.84 | PASSES |
| Lean (bet the side BTC is on now) | 7540 | 75.6% | 74.9% | +0.007 | -0.002 to +0.016 | $+518.07 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4690 | 32.2% | 28.4% | +0.038 | +0.027 to +0.049 | $+1774.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 271 | 85.6% | 72.1% | +0.135 | +0.093 to +0.177 | $+365.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1664 vs market 0.1688 -> **model is sharper**

## 2:00 left (8405 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7895 | 61.8% | 59.4% | +0.024 | +0.016 to +0.032 | $+1866.14 | PASSES |
| Lean (bet the side BTC is on now) | 7786 | 81.7% | 79.7% | +0.020 | +0.012 to +0.028 | $+1568.50 | PASSES |
| Edge (model beats the ask by 3c+) | 6246 | 22.5% | 20.1% | +0.024 | +0.015 to +0.032 | $+1481.03 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 246 | 89.8% | 72.1% | +0.177 | +0.139 to +0.215 | $+435.20 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1309 vs market 0.1314 -> **model is sharper**

## 1:00 left (8398 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6368 | 50.5% | 47.3% | +0.032 | +0.024 to +0.040 | $+2036.95 | PASSES |
| Lean (bet the side BTC is on now) | 5342 | 86.7% | 81.6% | +0.051 | +0.042 to +0.060 | $+2715.55 | PASSES |
| Edge (model beats the ask by 3c+) | 7396 | 14.6% | 11.9% | +0.027 | +0.021 to +0.032 | $+1970.88 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0837 vs market 0.0894 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8798, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=8796, bias $-1.33, sd $32.15 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9464 | 4871 | 55% | 57% |
| 60%-70% | 8592 | 5281 | 65% | 71% |
| 70%-80% | 6882 | 4740 | 75% | 83% |
| 80%-90% | 13827 | 6468 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8784 | 38596 | 0.1538 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8832 (8784 with decision logging, v16+)
- Markets with a signal: 2476
- Alerts attempted: 1150 · delivered: 1122 · delivery failed: 28
- Simulated fills (quote available, size not verified): 287
- Expired alerts: 835 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 991 markets, would have won 684, +951.84 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 437 markets, would have won 350, +1173.96 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 57 markets, would have won 47, +105.27 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1067/1122 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9261 · valid comparisons: 8389
- Missing/untrusted: 187 sampling gaps (>6s hole or <20 samples), 647 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.60, typical gap $14.80, worst $559.71
- Coinbase would have named the wrong winner: 174/8389 (2.1%)
- Rounds settling within $10 of the target: 1069, wrong winner 163 (15%)
- Rounds settling within $25 of the target: 2581, wrong winner 170 (7%)
- Rounds settling within $50 of the target: 4457, wrong winner 170 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1121 (goal: 300)
- Simulated paper trades: 287 · no-trade (expired/unconfirmed): 834
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 119/287 = 41% vs break-even 45.5% (price paid + fee)
- Paper P&L after fees: -319.55 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1150
- Coinbase trade -> we received it: median 1002 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 571/1121 | 550 | 0 | +686.70 |
| 10s | 499/1121 | 622 | 0 | +501.42 |
| 20s | 391/1121 | 730 | 0 | +12.76 |
| 30s | 287/1121 | 834 | 0 | -319.55 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 843 · loops: 1390706 · loops over 5s: 86 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

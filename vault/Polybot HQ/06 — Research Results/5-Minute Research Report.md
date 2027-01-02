---
polybot_auto: true
updated: 2027-01-02 07:28 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2027-01-02 07:27 UTC | 49297 checkpoints logged | 43143 graded | 10005 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9957 settled rounds observed · 1287 alerts (1249 delivered) · **331 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 200/9515 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 978
2. **Model vs market accuracy (Brier, lower is better):** model 0.1533 vs market 0.1566 on 9957 rounds -> model sharper
3. **Simulated profit after fees:** -318.93 on 331 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.24 to +0.31
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 331 trades at the live 0.11 coefficient -347.09 · zero fee -140.87. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 658/1249 · 10s 575/1249 · 20s 438/1249 · 30s 331/1249
5. **Max drawdown:** -447.03
6. **Loop health and missing data:** 955 runs, stalls over 5s 100/1575456 loops, longest BTC price gap 1162.7s · checks with no market quote 6044/49025 (book fallback used 15338) · bad close samples 205 · undelivered alerts 38 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 331/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 331/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 760/1248 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 331 tickets at every delay (right 140/331): 5s -402.36 · 10s -412.20 · 20s -404.69 · 30s -318.93. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 327, of which right 219/327. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7600 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7552 | 65.9% | 65.3% | +0.007 | -0.004 to +0.017 | $+505.83 | NO EDGE |
| Lean (bet the side BTC is on now) | 7563 | 68.1% | 67.5% | +0.005 | -0.005 to +0.015 | $+391.24 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3718 | 45.0% | 38.6% | +0.064 | +0.049 to +0.078 | $+2368.43 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1484 | 63.7% | 50.7% | +0.130 | +0.106 to +0.154 | $+1928.92 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2091 -> **model is sharper**

## 3:30 left (8142 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8077 | 65.7% | 64.2% | +0.016 | +0.006 to +0.025 | $+1253.51 | PASSES |
| Lean (bet the side BTC is on now) | 8093 | 72.6% | 71.7% | +0.009 | -0.000 to +0.018 | $+733.08 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4580 | 38.2% | 33.3% | +0.048 | +0.036 to +0.060 | $+2206.33 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 924 | 62.7% | 50.9% | +0.118 | +0.088 to +0.148 | $+1090.86 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1842 vs market 0.1886 -> **model is sharper**

## 3:00 left (8407 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8306 | 65.8% | 63.5% | +0.023 | +0.015 to +0.032 | $+1942.11 | PASSES |
| Lean (bet the side BTC is on now) | 8321 | 75.7% | 74.9% | +0.009 | -0.000 to +0.017 | $+711.05 | NO EDGE |
| Edge (model beats the ask by 3c+) | 5193 | 32.2% | 28.5% | +0.037 | +0.027 to +0.048 | $+1944.19 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 293 | 85.7% | 72.2% | +0.135 | +0.095 to +0.175 | $+395.24 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1662 vs market 0.1683 -> **model is sharper**

## 2:00 left (9473 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8887 | 61.6% | 59.2% | +0.024 | +0.017 to +0.032 | $+2139.73 | PASSES |
| Lean (bet the side BTC is on now) | 8762 | 81.5% | 79.5% | +0.020 | +0.012 to +0.027 | $+1709.91 | PASSES |
| Edge (model beats the ask by 3c+) | 7108 | 22.5% | 20.2% | +0.023 | +0.015 to +0.031 | $+1648.42 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 282 | 90.1% | 72.2% | +0.179 | +0.144 to +0.214 | $+504.50 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1311 vs market 0.1312 -> **model is sharper**

## 1:00 left (9521 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7213 | 50.4% | 47.3% | +0.031 | +0.024 to +0.038 | $+2258.92 | PASSES |
| Lean (bet the side BTC is on now) | 6054 | 86.4% | 81.3% | +0.050 | +0.042 to +0.059 | $+3050.93 | PASSES |
| Edge (model beats the ask by 3c+) | 8401 | 14.7% | 12.0% | +0.027 | +0.022 to +0.033 | $+2272.14 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0849 vs market 0.0901 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9971, bias $-0.00, sd $0.16 (set BASIS_SD near 0)
- spot at open: n=9969, bias $-1.52, sd $30.87 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 10495 | 5425 | 55% | 57% |
| 60%-70% | 9497 | 5840 | 65% | 71% |
| 70%-80% | 7689 | 5300 | 75% | 83% |
| 80%-90% | 15451 | 7295 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9957 | 42963 | 0.1533 | 0.1566 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 10005 (9957 with decision logging, v16+)
- Markets with a signal: 2737
- Alerts attempted: 1287 · delivered: 1249 · delivery failed: 38
- Simulated fills (quote available, size not verified): 331
- Expired alerts: 918 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1092 markets, would have won 761, +1094.82 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 471 markets, would have won 376, +1260.00 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 10 markets, would have won 5, -3.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 61 markets, would have won 51, +119.29 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1191/1249 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 10493 · valid comparisons: 9515
- Missing/untrusted: 205 sampling gaps (>6s hole or <20 samples), 735 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.73, typical gap $13.99, worst $559.71
- Coinbase would have named the wrong winner: 200/9515 (2.1%)
- Rounds settling within $10 of the target: 1264, wrong winner 185 (15%)
- Rounds settling within $25 of the target: 3011, wrong winner 196 (7%)
- Rounds settling within $50 of the target: 5168, wrong winner 196 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1248 (goal: 300)
- Simulated paper trades: 331 · no-trade (expired/unconfirmed): 917
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 140/331 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -318.93 at $10 a trade · max drawdown: -447.03

## Ticket speed (measured, not assumed)

- Tickets: 1287
- Coinbase trade -> we received it: median 1012 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 67 ms (worst 614)
- Decision -> Discord accepted: median 1613 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 658/1248 | 590 | 0 | +738.98 |
| 10s | 575/1248 | 673 | 0 | +531.76 |
| 20s | 438/1248 | 810 | 0 | +42.81 |
| 30s | 331/1248 | 917 | 0 | -318.93 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 955 · loops: 1575456 · loops over 5s: 100 (0.01%)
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

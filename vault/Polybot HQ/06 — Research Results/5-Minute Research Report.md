---
polybot_auto: true
updated: 2026-12-04 18:02 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-04 18:02 UTC | 12497 checkpoints logged | 12044 graded | 2549 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2501 settled rounds observed · 384 alerts (378 delivered) · **113 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 81/2419 valid rounds (3.3%) where Coinbase points at the wrong winner · missing 162
2. **Model vs market accuracy (Brier, lower is better):** model 0.1561 vs market 0.1588 on 2501 rounds -> model sharper
3. **Simulated profit after fees:** -155.91 on 113 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.50 to +0.75
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 113 trades at the live 0.11 coefficient -165.58 · zero fee -94.75. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 191/378 · 10s 181/378 · 20s 157/378 · 30s 113/378
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 235 runs, stalls over 5s 20/387686 loops, longest BTC price gap 21.8s · checks with no market quote 356/12225 (book fallback used 4972) · bad close samples 50 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 113/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 113/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 223/378 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 113 tickets at every delay (right 47/113): 5s -173.38 · 10s -175.47 · 20s -165.09 · 30s -155.91. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 78, of which right 53/78. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2296 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2284 | 66.7% | 65.7% | +0.010 | -0.008 to +0.029 | $+236.12 | NO EDGE |
| Lean (bet the side BTC is on now) | 2287 | 67.8% | 67.9% | -0.001 | -0.020 to +0.018 | $-22.66 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1196 | 45.1% | 39.2% | +0.059 | +0.034 to +0.084 | $+705.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 500 | 61.8% | 51.1% | +0.107 | +0.065 to +0.149 | $+535.22 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2097 -> **model is sharper**

## 3:30 left (2433 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2412 | 65.5% | 64.4% | +0.011 | -0.006 to +0.028 | $+266.74 | NO EDGE |
| Lean (bet the side BTC is on now) | 2418 | 72.6% | 71.9% | +0.007 | -0.010 to +0.024 | $+168.60 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1419 | 37.4% | 33.3% | +0.040 | +0.018 to +0.063 | $+573.86 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 267 | 59.2% | 50.9% | +0.083 | +0.025 to +0.141 | $+222.00 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1846 vs market 0.1879 -> **model is sharper**

## 3:00 left (2451 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2419 | 67.3% | 64.0% | +0.033 | +0.017 to +0.049 | $+796.88 | PASSES |
| Lean (bet the side BTC is on now) | 2422 | 75.9% | 75.4% | +0.005 | -0.012 to +0.021 | $+109.51 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1574 | 31.9% | 28.8% | +0.031 | +0.012 to +0.051 | $+492.51 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 110 | 86.4% | 72.1% | +0.143 | +0.077 to +0.208 | $+157.14 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1648 vs market 0.1663 -> **model is sharper**

## 2:00 left (2451 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2269 | 60.9% | 59.6% | +0.013 | -0.002 to +0.028 | $+296.90 | NO EDGE |
| Lean (bet the side BTC is on now) | 2224 | 81.6% | 80.5% | +0.011 | -0.004 to +0.026 | $+244.18 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1856 | 20.9% | 19.5% | +0.013 | -0.001 to +0.028 | $+249.92 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 66 | 87.9% | 72.5% | +0.154 | +0.073 to +0.234 | $+101.32 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1300 vs market 0.1290 -> **market is sharper**

## 1:00 left (2413 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1769 | 49.1% | 46.1% | +0.030 | +0.016 to +0.045 | $+539.05 | PASSES |
| Lean (bet the side BTC is on now) | 1451 | 85.7% | 81.4% | +0.043 | +0.025 to +0.061 | $+624.39 | PASSES |
| Edge (model beats the ask by 3c+) | 2147 | 14.3% | 11.6% | +0.028 | +0.017 to +0.039 | $+599.12 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0858 vs market 0.0908 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2544, bias $-0.01, sd $0.33 (set BASIS_SD near 0)
- spot at open: n=2543, bias $-4.79, sd $30.67 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2851 | 1458 | 55% | 57% |
| 60%-70% | 2643 | 1588 | 65% | 70% |
| 70%-80% | 2183 | 1450 | 75% | 81% |
| 80%-90% | 4356 | 1914 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2501 | 11864 | 0.1561 | 0.1588 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2549 (2501 with decision logging, v16+)
- Markets with a signal: 851
- Alerts attempted: 384 · delivered: 378 · delivery failed: 6
- Simulated fills (quote available, size not verified): 113
- Expired alerts: 265 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 339 markets, would have won 223, +208.00 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 172 markets, would have won 133, +427.60 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 343/378 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2581 · valid comparisons: 2419
- Missing/untrusted: 50 sampling gaps (>6s hole or <20 samples), 104 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.64, typical gap $5.78, worst $109.38
- Coinbase would have named the wrong winner: 81/2419 (3.3%)
- Rounds settling within $10 of the target: 291, wrong winner 75 (26%)
- Rounds settling within $25 of the target: 722, wrong winner 81 (11%)
- Rounds settling within $50 of the target: 1244, wrong winner 81 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 378 (goal: 300)
- Simulated paper trades: 113 · no-trade (expired/unconfirmed): 265
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 47/113 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -155.91 at $10 a trade · max drawdown: -208.79

## Ticket speed (measured, not assumed)

- Tickets: 384
- Coinbase trade -> we received it: median 987 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 278)
- Decision -> Discord accepted: median 1576 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 191/378 | 187 | 0 | +114.38 |
| 10s | 181/378 | 197 | 0 | +89.71 |
| 20s | 157/378 | 221 | 0 | +15.61 |
| 30s | 113/378 | 265 | 0 | -155.91 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 235 · loops: 387686 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

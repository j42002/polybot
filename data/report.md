# polybot report

Updated 2026-12-01 08:25 UTC | 8006 checkpoints logged | 7731 graded | 1628 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1580 settled rounds observed · 281 alerts (276 delivered) · **94 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 60/1539 valid rounds (3.9%) where Coinbase points at the wrong winner · missing 86
2. **Model vs market accuracy (Brier, lower is better):** model 0.1574 vs market 0.1593 on 1580 rounds -> model sharper
3. **Simulated profit after fees:** -109.39 on 94 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -3.51 to +1.18
4. **Quote available at simulated tap (size not verified):** 5s 142/276 · 10s 136/276 · 20s 122/276 · 30s 94/276
5. **Max drawdown:** -157.53
6. **Loop health and missing data:** 148 runs, stalls over 5s 19/244143 loops, longest BTC price gap 21.8s · checks with no market quote 178/7734 (book fallback used 3160) · bad close samples 36 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 94/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 94/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 159/275 delivered alerts (58%) vs average break-even 51% at the alert price.
- Same 94 tickets at every delay (right 40/94): 5s -128.45 · 10s -130.46 · 20s -122.58 · 30s -109.39. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 48, of which right 29/48. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1504 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1501 | 68.1% | 65.5% | +0.026 | +0.003 to +0.049 | $+395.67 | PASSES |
| Lean (bet the side BTC is on now) | 1504 | 67.8% | 67.5% | +0.003 | -0.021 to +0.026 | $+38.67 | NO EDGE |
| Edge (model beats the ask by 3c+) | 827 | 47.6% | 41.4% | +0.062 | +0.032 to +0.093 | $+513.36 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 381 | 63.5% | 51.6% | +0.119 | +0.071 to +0.167 | $+452.69 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2033 vs market 0.2095 -> **model is sharper**

## 3:30 left (1557 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1549 | 65.4% | 64.1% | +0.013 | -0.009 to +0.034 | $+196.68 | NO EDGE |
| Lean (bet the side BTC is on now) | 1555 | 71.3% | 71.7% | -0.004 | -0.026 to +0.017 | $-67.58 | NO EDGE |
| Edge (model beats the ask by 3c+) | 926 | 38.1% | 35.0% | +0.031 | +0.003 to +0.059 | $+286.88 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 178 | 54.5% | 50.9% | +0.036 | -0.035 to +0.108 | $+64.28 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1866 vs market 0.1874 -> **model is sharper**

## 3:00 left (1562 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1550 | 66.4% | 62.9% | +0.035 | +0.014 to +0.055 | $+534.77 | PASSES |
| Lean (bet the side BTC is on now) | 1552 | 75.3% | 74.8% | +0.005 | -0.015 to +0.026 | $+82.93 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1007 | 33.6% | 30.6% | +0.030 | +0.006 to +0.054 | $+301.67 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 90 | 85.6% | 71.8% | +0.138 | +0.064 to +0.211 | $+123.93 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1663 vs market 0.1686 -> **model is sharper**

## 2:00 left (1566 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1466 | 60.2% | 58.5% | +0.018 | -0.001 to +0.036 | $+259.37 | NO EDGE |
| Lean (bet the side BTC is on now) | 1434 | 81.6% | 79.9% | +0.017 | -0.002 to +0.035 | $+237.43 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1178 | 22.2% | 20.7% | +0.015 | -0.004 to +0.034 | $+177.20 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 45 | 86.7% | 73.2% | +0.135 | +0.035 to +0.234 | $+60.54 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1296 vs market 0.1282 -> **market is sharper**

## 1:00 left (1542 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1147 | 48.8% | 46.5% | +0.023 | +0.005 to +0.041 | $+264.75 | PASSES |
| Lean (bet the side BTC is on now) | 950 | 84.6% | 81.2% | +0.034 | +0.012 to +0.056 | $+324.65 | PASSES |
| Edge (model beats the ask by 3c+) | 1368 | 13.8% | 11.5% | +0.023 | +0.010 to +0.037 | $+317.76 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0891 vs market 0.0915 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1628, bias $-0.02, sd $0.40 (set BASIS_SD near 0)
- spot at open: n=1627, bias $-6.17, sd $22.27 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1829 | 928 | 55% | 56% |
| 60%-70% | 1689 | 999 | 65% | 69% |
| 70%-80% | 1429 | 937 | 75% | 80% |
| 80%-90% | 2773 | 1194 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1580 | 7551 | 0.1574 | 0.1593 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1628 (1580 with decision logging, v16+)
- Markets with a signal: 616
- Alerts attempted: 281 · delivered: 276 · delivery failed: 5
- Simulated fills (quote available, size not verified): 94
- Expired alerts: 182 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 244 markets, would have won 160, +132.92 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 129 markets, would have won 99, +304.20 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 14 markets, would have won 11, +24.76 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 245/276 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1625 · valid comparisons: 1539
- Missing/untrusted: 36 sampling gaps (>6s hole or <20 samples), 50 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.24, typical gap $5.19, worst $23.86
- Coinbase would have named the wrong winner: 60/1539 (3.9%)
- Rounds settling within $10 of the target: 212, wrong winner 56 (26%)
- Rounds settling within $25 of the target: 541, wrong winner 60 (11%)
- Rounds settling within $50 of the target: 906, wrong winner 60 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 275 (goal: 300)
- Simulated paper trades: 94 · no-trade (expired/unconfirmed): 181
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 40/94 = 43% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -109.39 at $10 a trade · max drawdown: -157.53

## Ticket speed (measured, not assumed)

- Tickets: 281
- Coinbase trade -> we received it: median 1027 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 240)
- Decision -> Discord accepted: median 1547 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 142/275 | 133 | 0 | -48.88 |
| 10s | 136/275 | 139 | 0 | -54.92 |
| 20s | 122/275 | 153 | 0 | -49.39 |
| 30s | 94/275 | 181 | 0 | -109.39 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 148 · loops: 244143 · loops over 5s: 19 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

# polybot report

Updated 2026-12-01 06:34 UTC | 7906 checkpoints logged | 7632 graded | 1608 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1560 settled rounds observed · 278 alerts (273 delivered) · **92 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 60/1521 valid rounds (3.9%) where Coinbase points at the wrong winner · missing 83
2. **Model vs market accuracy (Brier, lower is better):** model 0.1578 vs market 0.1598 on 1560 rounds -> model sharper
3. **Simulated profit after fees:** -87.97 on 92 trades of $10 · win rate 43% vs break-even 46%, 95% range per trade -3.34 to +1.42
4. **Quote available at simulated tap (size not verified):** 5s 140/273 · 10s 134/273 · 20s 120/273 · 30s 92/273
5. **Max drawdown:** -157.53
6. **Loop health and missing data:** 146 runs, stalls over 5s 19/240844 loops, longest BTC price gap 21.8s · checks with no market quote 177/7634 (book fallback used 3122) · bad close samples 35 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 92/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 92/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 159/273 delivered alerts (58%) vs average break-even 51% at the alert price.
- Same 92 tickets at every delay (right 40/92): 5s -107.27 · 10s -109.28 · 20s -101.40 · 30s -87.97. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 48, of which right 29/48. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1485 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1482 | 67.9% | 65.4% | +0.026 | +0.003 to +0.049 | $+383.64 | PASSES |
| Lean (bet the side BTC is on now) | 1485 | 67.6% | 67.4% | +0.002 | -0.021 to +0.025 | $+29.94 | NO EDGE |
| Edge (model beats the ask by 3c+) | 815 | 48.2% | 41.6% | +0.066 | +0.035 to +0.097 | $+538.26 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 379 | 63.9% | 51.7% | +0.122 | +0.073 to +0.170 | $+460.74 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2033 vs market 0.2099 -> **model is sharper**

## 3:30 left (1537 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1529 | 65.3% | 64.1% | +0.012 | -0.009 to +0.034 | $+190.87 | NO EDGE |
| Lean (bet the side BTC is on now) | 1535 | 71.0% | 71.6% | -0.006 | -0.027 to +0.016 | $-88.82 | NO EDGE |
| Edge (model beats the ask by 3c+) | 911 | 38.4% | 35.2% | +0.032 | +0.004 to +0.060 | $+293.08 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 178 | 54.5% | 50.9% | +0.036 | -0.035 to +0.108 | $+64.28 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1872 vs market 0.1882 -> **model is sharper**

## 3:00 left (1542 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1530 | 66.2% | 62.9% | +0.033 | +0.012 to +0.053 | $+499.83 | PASSES |
| Lean (bet the side BTC is on now) | 1532 | 75.1% | 74.7% | +0.004 | -0.016 to +0.025 | $+63.84 | NO EDGE |
| Edge (model beats the ask by 3c+) | 989 | 33.9% | 30.7% | +0.031 | +0.007 to +0.056 | $+311.36 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 89 | 85.4% | 71.9% | +0.135 | +0.061 to +0.210 | $+120.36 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1670 vs market 0.1694 -> **model is sharper**

## 2:00 left (1546 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1450 | 60.1% | 58.3% | +0.018 | -0.001 to +0.036 | $+260.63 | NO EDGE |
| Lean (bet the side BTC is on now) | 1418 | 81.5% | 79.9% | +0.016 | -0.003 to +0.035 | $+225.97 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1163 | 22.4% | 20.8% | +0.016 | -0.003 to +0.035 | $+182.49 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 44 | 86.4% | 73.0% | +0.134 | +0.032 to +0.236 | $+58.89 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1301 vs market 0.1289 -> **market is sharper**

## 1:00 left (1522 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1135 | 49.0% | 46.8% | +0.022 | +0.004 to +0.040 | $+251.73 | PASSES |
| Lean (bet the side BTC is on now) | 941 | 84.6% | 81.1% | +0.035 | +0.013 to +0.056 | $+324.65 | PASSES |
| Edge (model beats the ask by 3c+) | 1350 | 13.9% | 11.6% | +0.023 | +0.009 to +0.036 | $+307.95 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0894 vs market 0.0915 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1608, bias $-0.02, sd $0.41 (set BASIS_SD near 0)
- spot at open: n=1607, bias $-6.17, sd $22.31 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1815 | 919 | 55% | 55% |
| 60%-70% | 1667 | 986 | 65% | 69% |
| 70%-80% | 1409 | 923 | 75% | 80% |
| 80%-90% | 2730 | 1176 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1560 | 7452 | 0.1578 | 0.1598 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1608 (1560 with decision logging, v16+)
- Markets with a signal: 612
- Alerts attempted: 278 · delivered: 273 · delivery failed: 5
- Simulated fills (quote available, size not verified): 92
- Expired alerts: 181 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 242 markets, would have won 158, +127.69 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 129 markets, would have won 99, +304.20 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 14 markets, would have won 11, +24.76 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 243/273 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1604 · valid comparisons: 1521
- Missing/untrusted: 35 sampling gaps (>6s hole or <20 samples), 48 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.27, typical gap $5.21, worst $23.86
- Coinbase would have named the wrong winner: 60/1521 (3.9%)
- Rounds settling within $10 of the target: 210, wrong winner 56 (27%)
- Rounds settling within $25 of the target: 536, wrong winner 60 (11%)
- Rounds settling within $50 of the target: 898, wrong winner 60 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 273 (goal: 300)
- Simulated paper trades: 92 · no-trade (expired/unconfirmed): 181
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 40/92 = 43% vs break-even 45.8% (price paid + fee)
- Paper P&L after fees: -87.97 at $10 a trade · max drawdown: -157.53

## Ticket speed (measured, not assumed)

- Tickets: 278
- Coinbase trade -> we received it: median 1040 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 240)
- Decision -> Discord accepted: median 1547 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 140/273 | 133 | 0 | -27.70 |
| 10s | 134/273 | 139 | 0 | -33.74 |
| 20s | 120/273 | 153 | 0 | -28.21 |
| 30s | 92/273 | 181 | 0 | -87.97 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 146 · loops: 240844 · loops over 5s: 19 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

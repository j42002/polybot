# polybot report

Updated 2026-12-01 13:57 UTC | 8313 checkpoints logged | 8032 graded | 1691 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1643 settled rounds observed · 286 alerts (280 delivered) · **94 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 61/1601 valid rounds (3.8%) where Coinbase points at the wrong winner · missing 90
2. **Model vs market accuracy (Brier, lower is better):** model 0.1584 vs market 0.1607 on 1643 rounds -> model sharper
3. **Simulated profit after fees:** -109.39 on 94 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -3.51 to +1.18
4. **Quote available at simulated tap (size not verified):** 5s 143/280 · 10s 136/280 · 20s 122/280 · 30s 94/280
5. **Max drawdown:** -157.53
6. **Loop health and missing data:** 154 runs, stalls over 5s 20/254039 loops, longest BTC price gap 21.8s · checks with no market quote 181/8041 (book fallback used 3298) · bad close samples 36 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 94/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 94/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 163/279 delivered alerts (58%) vs average break-even 51% at the alert price.
- Same 94 tickets at every delay (right 40/94): 5s -128.45 · 10s -130.46 · 20s -122.58 · 30s -109.39. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 48, of which right 29/48. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1564 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1561 | 67.5% | 65.6% | +0.020 | -0.003 to +0.042 | $+305.00 | NO EDGE |
| Lean (bet the side BTC is on now) | 1564 | 67.3% | 67.6% | -0.003 | -0.026 to +0.020 | $-45.79 | NO EDGE |
| Edge (model beats the ask by 3c+) | 853 | 47.4% | 41.2% | +0.061 | +0.031 to +0.091 | $+522.07 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 390 | 63.3% | 51.6% | +0.117 | +0.069 to +0.165 | $+456.65 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2050 vs market 0.2108 -> **model is sharper**

## 3:30 left (1618 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1610 | 65.3% | 64.2% | +0.010 | -0.011 to +0.032 | $+169.03 | NO EDGE |
| Lean (bet the side BTC is on now) | 1616 | 71.0% | 71.8% | -0.007 | -0.028 to +0.014 | $-115.59 | NO EDGE |
| Edge (model beats the ask by 3c+) | 962 | 38.4% | 34.8% | +0.036 | +0.008 to +0.063 | $+341.60 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 183 | 55.2% | 51.0% | +0.042 | -0.029 to +0.112 | $+75.96 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1877 vs market 0.1891 -> **model is sharper**

## 3:00 left (1622 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1610 | 66.6% | 63.0% | +0.037 | +0.017 to +0.057 | $+592.13 | PASSES |
| Lean (bet the side BTC is on now) | 1612 | 75.1% | 74.9% | +0.002 | -0.018 to +0.022 | $+31.87 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1042 | 33.6% | 30.3% | +0.033 | +0.009 to +0.057 | $+344.35 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 92 | 85.9% | 71.8% | +0.141 | +0.069 to +0.213 | $+129.74 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1670 vs market 0.1695 -> **model is sharper**

## 2:00 left (1626 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1522 | 60.2% | 58.5% | +0.017 | -0.001 to +0.035 | $+259.85 | NO EDGE |
| Lean (bet the side BTC is on now) | 1489 | 81.5% | 80.0% | +0.015 | -0.003 to +0.034 | $+226.64 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1220 | 22.0% | 20.5% | +0.015 | -0.003 to +0.034 | $+186.83 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 46 | 87.0% | 72.9% | +0.141 | +0.042 to +0.239 | $+64.71 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1304 vs market 0.1291 -> **market is sharper**

## 1:00 left (1602 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1193 | 48.7% | 46.3% | +0.024 | +0.007 to +0.042 | $+291.25 | PASSES |
| Lean (bet the side BTC is on now) | 987 | 84.5% | 81.1% | +0.034 | +0.012 to +0.055 | $+332.65 | PASSES |
| Edge (model beats the ask by 3c+) | 1424 | 14.0% | 11.4% | +0.026 | +0.013 to +0.040 | $+374.58 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0892 vs market 0.0932 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1691, bias $-0.02, sd $0.40 (set BASIS_SD near 0)
- spot at open: n=1690, bias $-6.01, sd $22.06 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1899 | 964 | 55% | 56% |
| 60%-70% | 1760 | 1041 | 65% | 68% |
| 70%-80% | 1482 | 972 | 75% | 80% |
| 80%-90% | 2880 | 1241 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1643 | 7852 | 0.1584 | 0.1607 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1691 (1643 with decision logging, v16+)
- Markets with a signal: 632
- Alerts attempted: 286 · delivered: 280 · delivery failed: 6
- Simulated fills (quote available, size not verified): 94
- Expired alerts: 186 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 248 markets, would have won 163, +139.07 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 134 markets, would have won 103, +318.65 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 17 markets, would have won 12, +15.00 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 249/280 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1691 · valid comparisons: 1601
- Missing/untrusted: 36 sampling gaps (>6s hole or <20 samples), 54 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.10, typical gap $5.17, worst $23.86
- Coinbase would have named the wrong winner: 61/1601 (3.8%)
- Rounds settling within $10 of the target: 221, wrong winner 57 (26%)
- Rounds settling within $25 of the target: 560, wrong winner 61 (11%)
- Rounds settling within $50 of the target: 940, wrong winner 61 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 279 (goal: 300)
- Simulated paper trades: 94 · no-trade (expired/unconfirmed): 185
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 40/94 = 43% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -109.39 at $10 a trade · max drawdown: -157.53

## Ticket speed (measured, not assumed)

- Tickets: 286
- Coinbase trade -> we received it: median 1027 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 240)
- Decision -> Discord accepted: median 1547 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 142/279 | 137 | 0 | -48.88 |
| 10s | 136/279 | 143 | 0 | -54.92 |
| 20s | 122/279 | 157 | 0 | -49.39 |
| 30s | 94/279 | 185 | 0 | -109.39 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 154 · loops: 254039 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

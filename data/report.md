# polybot report

Updated 2026-12-01 07:29 UTC | 7956 checkpoints logged | 7682 graded | 1618 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1570 settled rounds observed · 279 alerts (274 delivered) · **93 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 60/1530 valid rounds (3.9%) where Coinbase points at the wrong winner · missing 85
2. **Model vs market accuracy (Brier, lower is better):** model 0.1578 vs market 0.1598 on 1570 rounds -> model sharper
3. **Simulated profit after fees:** -98.66 on 93 trades of $10 · win rate 43% vs break-even 46%, 95% range per trade -3.42 to +1.30
4. **Quote available at simulated tap (size not verified):** 5s 141/274 · 10s 135/274 · 20s 121/274 · 30s 93/274
5. **Max drawdown:** -157.53
6. **Loop health and missing data:** 147 runs, stalls over 5s 19/242494 loops, longest BTC price gap 21.8s · checks with no market quote 177/7684 (book fallback used 3141) · bad close samples 36 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 93/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 93/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 159/274 delivered alerts (58%) vs average break-even 51% at the alert price.
- Same 93 tickets at every delay (right 40/93): 5s -117.86 · 10s -119.87 · 20s -111.99 · 30s -98.66. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 48, of which right 29/48. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1495 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1492 | 68.0% | 65.4% | +0.026 | +0.002 to +0.049 | $+381.82 | PASSES |
| Lean (bet the side BTC is on now) | 1495 | 67.7% | 67.4% | +0.002 | -0.021 to +0.026 | $+36.81 | NO EDGE |
| Edge (model beats the ask by 3c+) | 821 | 48.0% | 41.6% | +0.064 | +0.034 to +0.095 | $+527.69 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 380 | 63.7% | 51.7% | +0.120 | +0.072 to +0.168 | $+456.71 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2035 vs market 0.2098 -> **model is sharper**

## 3:30 left (1547 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1539 | 65.3% | 64.1% | +0.012 | -0.010 to +0.034 | $+183.39 | NO EDGE |
| Lean (bet the side BTC is on now) | 1545 | 71.1% | 71.6% | -0.006 | -0.027 to +0.016 | $-89.89 | NO EDGE |
| Edge (model beats the ask by 3c+) | 918 | 38.3% | 35.1% | +0.032 | +0.005 to +0.060 | $+297.44 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 178 | 54.5% | 50.9% | +0.036 | -0.035 to +0.108 | $+64.28 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1871 vs market 0.1880 -> **model is sharper**

## 3:00 left (1552 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1540 | 66.2% | 62.9% | +0.033 | +0.013 to +0.054 | $+514.54 | PASSES |
| Lean (bet the side BTC is on now) | 1542 | 75.2% | 74.8% | +0.004 | -0.016 to +0.025 | $+62.39 | NO EDGE |
| Edge (model beats the ask by 3c+) | 998 | 33.7% | 30.6% | +0.030 | +0.006 to +0.055 | $+302.05 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 89 | 85.4% | 71.9% | +0.135 | +0.061 to +0.210 | $+120.36 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1668 vs market 0.1691 -> **model is sharper**

## 2:00 left (1556 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1458 | 60.2% | 58.4% | +0.018 | -0.001 to +0.036 | $+258.51 | NO EDGE |
| Lean (bet the side BTC is on now) | 1426 | 81.5% | 79.9% | +0.016 | -0.003 to +0.035 | $+228.36 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1169 | 22.3% | 20.8% | +0.016 | -0.003 to +0.035 | $+184.01 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 44 | 86.4% | 73.0% | +0.134 | +0.032 to +0.236 | $+58.89 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1301 vs market 0.1289 -> **market is sharper**

## 1:00 left (1532 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1140 | 48.9% | 46.6% | +0.023 | +0.005 to +0.041 | $+263.40 | PASSES |
| Lean (bet the side BTC is on now) | 945 | 84.6% | 81.2% | +0.034 | +0.012 to +0.056 | $+320.75 | PASSES |
| Edge (model beats the ask by 3c+) | 1360 | 13.9% | 11.6% | +0.023 | +0.010 to +0.037 | $+319.07 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0894 vs market 0.0918 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1618, bias $-0.02, sd $0.41 (set BASIS_SD near 0)
- spot at open: n=1617, bias $-6.20, sd $22.27 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1821 | 924 | 55% | 55% |
| 60%-70% | 1678 | 992 | 65% | 69% |
| 70%-80% | 1422 | 932 | 75% | 80% |
| 80%-90% | 2750 | 1185 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1570 | 7502 | 0.1578 | 0.1598 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1618 (1570 with decision logging, v16+)
- Markets with a signal: 613
- Alerts attempted: 279 · delivered: 274 · delivery failed: 5
- Simulated fills (quote available, size not verified): 93
- Expired alerts: 181 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 242 markets, would have won 158, +127.69 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 129 markets, would have won 99, +304.20 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 14 markets, would have won 11, +24.76 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 243/274 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1615 · valid comparisons: 1530
- Missing/untrusted: 36 sampling gaps (>6s hole or <20 samples), 49 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.26, typical gap $5.20, worst $23.86
- Coinbase would have named the wrong winner: 60/1530 (3.9%)
- Rounds settling within $10 of the target: 211, wrong winner 56 (27%)
- Rounds settling within $25 of the target: 539, wrong winner 60 (11%)
- Rounds settling within $50 of the target: 902, wrong winner 60 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 274 (goal: 300)
- Simulated paper trades: 93 · no-trade (expired/unconfirmed): 181
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 40/93 = 43% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -98.66 at $10 a trade · max drawdown: -157.53

## Ticket speed (measured, not assumed)

- Tickets: 279
- Coinbase trade -> we received it: median 1040 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 240)
- Decision -> Discord accepted: median 1547 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 141/274 | 133 | 0 | -38.29 |
| 10s | 135/274 | 139 | 0 | -44.33 |
| 20s | 121/274 | 153 | 0 | -38.80 |
| 30s | 93/274 | 181 | 0 | -98.66 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 147 · loops: 242494 · loops over 5s: 19 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

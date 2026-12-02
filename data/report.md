# polybot report

Updated 2026-12-02 09:20 UTC | 9413 checkpoints logged | 9098 graded | 1917 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1869 settled rounds observed · 312 alerts (306 delivered) · **97 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 65/1819 valid rounds (3.6%) where Coinbase points at the wrong winner · missing 102
2. **Model vs market accuracy (Brier, lower is better):** model 0.1552 vs market 0.1570 on 1869 rounds -> model sharper
3. **Simulated profit after fees:** -114.66 on 97 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.50 to +1.13
4. **Quote available at simulated tap (size not verified):** 5s 152/306 · 10s 143/306 · 20s 129/306 · 30s 98/306
5. **Max drawdown:** -167.79
6. **Loop health and missing data:** 175 runs, stalls over 5s 20/288686 loops, longest BTC price gap 21.8s · checks with no market quote 218/9141 (book fallback used 3771) · bad close samples 41 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 97/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 97/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 183/305 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 97 tickets at every delay (right 41/97): 5s -132.82 · 10s -134.80 · 20s -127.62 · 30s -114.66. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 54, of which right 34/54. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1759 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1756 | 67.7% | 65.7% | +0.020 | -0.001 to +0.041 | $+351.19 | NO EDGE |
| Lean (bet the side BTC is on now) | 1759 | 67.8% | 67.9% | -0.001 | -0.023 to +0.020 | $-21.53 | NO EDGE |
| Edge (model beats the ask by 3c+) | 952 | 46.1% | 40.3% | +0.058 | +0.030 to +0.086 | $+550.73 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 421 | 63.2% | 51.7% | +0.115 | +0.069 to +0.161 | $+485.05 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2026 vs market 0.2078 -> **model is sharper**

## 3:30 left (1838 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1829 | 65.7% | 64.5% | +0.012 | -0.007 to +0.032 | $+225.99 | NO EDGE |
| Lean (bet the side BTC is on now) | 1835 | 72.3% | 72.2% | +0.001 | -0.019 to +0.020 | $+14.79 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1093 | 36.9% | 33.9% | +0.030 | +0.005 to +0.055 | $+328.04 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 200 | 55.5% | 50.7% | +0.048 | -0.019 to +0.116 | $+96.76 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1837 vs market 0.1845 -> **model is sharper**

## 3:00 left (1843 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1827 | 67.2% | 63.6% | +0.036 | +0.018 to +0.055 | $+663.60 | PASSES |
| Lean (bet the side BTC is on now) | 1829 | 76.2% | 75.4% | +0.008 | -0.011 to +0.026 | $+143.31 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1198 | 32.6% | 29.5% | +0.031 | +0.009 to +0.053 | $+372.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 99 | 86.9% | 71.9% | +0.150 | +0.082 to +0.217 | $+148.41 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1633 vs market 0.1650 -> **model is sharper**

## 2:00 left (1843 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1715 | 60.2% | 58.4% | +0.018 | +0.001 to +0.035 | $+308.51 | PASSES |
| Lean (bet the side BTC is on now) | 1675 | 81.8% | 80.3% | +0.015 | -0.003 to +0.032 | $+246.86 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1390 | 20.9% | 19.7% | +0.012 | -0.005 to +0.029 | $+164.77 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 50 | 88.0% | 72.5% | +0.155 | +0.064 to +0.247 | $+77.57 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1278 vs market 0.1263 -> **market is sharper**

## 1:00 left (1815 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1343 | 48.5% | 46.0% | +0.025 | +0.009 to +0.041 | $+335.91 | PASSES |
| Lean (bet the side BTC is on now) | 1101 | 85.1% | 81.5% | +0.036 | +0.016 to +0.056 | $+396.02 | PASSES |
| Edge (model beats the ask by 3c+) | 1622 | 14.0% | 11.3% | +0.027 | +0.015 to +0.039 | $+436.35 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0863 vs market 0.0905 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1917, bias $-0.02, sd $0.37 (set BASIS_SD near 0)
- spot at open: n=1916, bias $-5.61, sd $22.08 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2115 | 1072 | 55% | 56% |
| 60%-70% | 1970 | 1169 | 65% | 70% |
| 70%-80% | 1652 | 1091 | 75% | 81% |
| 80%-90% | 3350 | 1427 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1869 | 8918 | 0.1552 | 0.157 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1917 (1869 with decision logging, v16+)
- Markets with a signal: 686
- Alerts attempted: 312 · delivered: 306 · delivery failed: 6
- Simulated fills (quote available, size not verified): 98
- Expired alerts: 208 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 266 markets, would have won 174, +141.91 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 148 markets, would have won 112, +332.62 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 273/306 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1921 · valid comparisons: 1819
- Missing/untrusted: 41 sampling gaps (>6s hole or <20 samples), 61 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.83, typical gap $5.10, worst $23.86
- Coinbase would have named the wrong winner: 65/1819 (3.6%)
- Rounds settling within $10 of the target: 242, wrong winner 61 (25%)
- Rounds settling within $25 of the target: 606, wrong winner 65 (11%)
- Rounds settling within $50 of the target: 1039, wrong winner 65 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 305 (goal: 300)
- Simulated paper trades: 97 · no-trade (expired/unconfirmed): 208
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 41/97 = 42% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -114.66 at $10 a trade · max drawdown: -167.79

## Ticket speed (measured, not assumed)

- Tickets: 312
- Coinbase trade -> we received it: median 1023 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1563 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 151/305 | 154 | 0 | -10.74 |
| 10s | 142/305 | 163 | 0 | -45.85 |
| 20s | 128/305 | 177 | 0 | -41.02 |
| 30s | 97/305 | 208 | 0 | -114.66 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 175 · loops: 288686 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

# polybot report

Updated 2026-12-02 14:52 UTC | 9720 checkpoints logged | 9395 graded | 1980 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1932 settled rounds observed · 318 alerts (312 delivered) · **100 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 71/1882 valid rounds (3.8%) where Coinbase points at the wrong winner · missing 105
2. **Model vs market accuracy (Brier, lower is better):** model 0.1564 vs market 0.1580 on 1932 rounds -> model sharper
3. **Simulated profit after fees:** -127.91 on 100 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.55 to +0.99
4. **Quote available at simulated tap (size not verified):** 5s 155/312 · 10s 146/312 · 20s 132/312 · 30s 100/312
5. **Max drawdown:** -184.12
6. **Loop health and missing data:** 181 runs, stalls over 5s 20/298586 loops, longest BTC price gap 21.8s · checks with no market quote 225/9448 (book fallback used 3911) · bad close samples 41 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 100/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 100/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 185/311 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 100 tickets at every delay (right 42/100): 5s -144.10 · 10s -146.08 · 20s -140.74 · 30s -127.91. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 55, of which right 35/55. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1817 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1814 | 67.6% | 65.8% | +0.018 | -0.003 to +0.039 | $+323.66 | NO EDGE |
| Lean (bet the side BTC is on now) | 1817 | 67.8% | 68.0% | -0.002 | -0.023 to +0.019 | $-37.75 | NO EDGE |
| Edge (model beats the ask by 3c+) | 979 | 45.8% | 40.1% | +0.056 | +0.029 to +0.084 | $+552.64 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 430 | 63.0% | 51.5% | +0.115 | +0.070 to +0.160 | $+494.20 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2028 vs market 0.2078 -> **model is sharper**

## 3:30 left (1898 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1889 | 65.5% | 64.4% | +0.011 | -0.008 to +0.031 | $+211.66 | NO EDGE |
| Lean (bet the side BTC is on now) | 1895 | 72.2% | 72.2% | +0.001 | -0.019 to +0.020 | $+10.33 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1124 | 36.3% | 33.7% | +0.026 | +0.001 to +0.051 | $+293.87 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 203 | 54.7% | 50.6% | +0.041 | -0.026 to +0.108 | $+82.58 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1845 vs market 0.1849 -> **model is sharper**

## 3:00 left (1902 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1884 | 66.8% | 63.6% | +0.032 | +0.014 to +0.050 | $+598.72 | PASSES |
| Lean (bet the side BTC is on now) | 1887 | 75.8% | 75.4% | +0.004 | -0.014 to +0.023 | $+84.91 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1239 | 32.4% | 29.4% | +0.030 | +0.008 to +0.051 | $+367.67 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 101 | 86.1% | 71.9% | +0.142 | +0.074 to +0.211 | $+143.63 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1645 vs market 0.1658 -> **model is sharper**

## 2:00 left (1903 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1771 | 60.0% | 58.6% | +0.014 | -0.002 to +0.031 | $+254.86 | NO EDGE |
| Lean (bet the side BTC is on now) | 1729 | 81.4% | 80.5% | +0.010 | -0.007 to +0.027 | $+168.64 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1439 | 20.8% | 19.6% | +0.012 | -0.005 to +0.029 | $+172.52 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 53 | 84.9% | 72.7% | +0.122 | +0.025 to +0.220 | $+64.92 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1298 vs market 0.1284 -> **market is sharper**

## 1:00 left (1875 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1388 | 48.4% | 45.8% | +0.026 | +0.010 to +0.042 | $+359.75 | PASSES |
| Lean (bet the side BTC is on now) | 1136 | 84.6% | 81.4% | +0.032 | +0.012 to +0.052 | $+368.55 | PASSES |
| Edge (model beats the ask by 3c+) | 1677 | 14.1% | 11.4% | +0.027 | +0.015 to +0.039 | $+451.72 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0885 vs market 0.0920 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1980, bias $-0.02, sd $0.37 (set BASIS_SD near 0)
- spot at open: n=1979, bias $-5.71, sd $21.97 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2186 | 1105 | 55% | 56% |
| 60%-70% | 2030 | 1206 | 65% | 70% |
| 70%-80% | 1712 | 1129 | 75% | 80% |
| 80%-90% | 3456 | 1473 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1932 | 9215 | 0.1564 | 0.158 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1980 (1932 with decision logging, v16+)
- Markets with a signal: 700
- Alerts attempted: 318 · delivered: 312 · delivery failed: 6
- Simulated fills (quote available, size not verified): 100
- Expired alerts: 212 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 275 markets, would have won 177, +122.18 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 148 markets, would have won 112, +332.62 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 279/312 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1987 · valid comparisons: 1882
- Missing/untrusted: 41 sampling gaps (>6s hole or <20 samples), 64 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.86, typical gap $5.04, worst $23.86
- Coinbase would have named the wrong winner: 71/1882 (3.8%)
- Rounds settling within $10 of the target: 256, wrong winner 67 (26%)
- Rounds settling within $25 of the target: 629, wrong winner 71 (11%)
- Rounds settling within $50 of the target: 1079, wrong winner 71 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 311 (goal: 300)
- Simulated paper trades: 100 · no-trade (expired/unconfirmed): 211
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 42/100 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -127.91 at $10 a trade · max drawdown: -184.12

## Ticket speed (measured, not assumed)

- Tickets: 318
- Coinbase trade -> we received it: median 1022 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1569 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 155/311 | 156 | 0 | -9.82 |
| 10s | 146/311 | 165 | 0 | -44.93 |
| 20s | 132/311 | 179 | 0 | -41.94 |
| 30s | 100/311 | 211 | 0 | -127.91 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 181 · loops: 298586 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

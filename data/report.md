# polybot report

Updated 2026-12-02 13:56 UTC | 9667 checkpoints logged | 9343 graded | 1969 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1921 settled rounds observed · 316 alerts (310 delivered) · **100 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 69/1871 valid rounds (3.7%) where Coinbase points at the wrong winner · missing 105
2. **Model vs market accuracy (Brier, lower is better):** model 0.1566 vs market 0.1582 on 1921 rounds -> model sharper
3. **Simulated profit after fees:** -127.91 on 100 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.55 to +0.99
4. **Quote available at simulated tap (size not verified):** 5s 154/310 · 10s 145/310 · 20s 131/310 · 30s 100/310
5. **Max drawdown:** -184.12
6. **Loop health and missing data:** 180 runs, stalls over 5s 20/296936 loops, longest BTC price gap 21.8s · checks with no market quote 225/9395 (book fallback used 3881) · bad close samples 41 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 100/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 100/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 184/310 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 100 tickets at every delay (right 42/100): 5s -144.10 · 10s -146.08 · 20s -140.74 · 30s -127.91. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 54, of which right 34/54. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1806 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1803 | 67.6% | 65.8% | +0.018 | -0.003 to +0.039 | $+330.19 | NO EDGE |
| Lean (bet the side BTC is on now) | 1806 | 67.8% | 68.0% | -0.002 | -0.023 to +0.019 | $-41.11 | NO EDGE |
| Edge (model beats the ask by 3c+) | 975 | 45.6% | 40.1% | +0.055 | +0.028 to +0.083 | $+540.03 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 428 | 62.9% | 51.6% | +0.113 | +0.067 to +0.158 | $+483.06 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2030 vs market 0.2080 -> **model is sharper**

## 3:30 left (1887 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1878 | 65.4% | 64.4% | +0.010 | -0.010 to +0.029 | $+180.92 | NO EDGE |
| Lean (bet the side BTC is on now) | 1884 | 72.1% | 72.2% | -0.001 | -0.020 to +0.019 | $-12.33 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1119 | 36.4% | 33.7% | +0.026 | +0.001 to +0.051 | $+293.74 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 203 | 54.7% | 50.6% | +0.041 | -0.026 to +0.108 | $+82.58 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1848 vs market 0.1851 -> **model is sharper**

## 3:00 left (1892 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1875 | 66.8% | 63.6% | +0.032 | +0.014 to +0.051 | $+608.62 | PASSES |
| Lean (bet the side BTC is on now) | 1878 | 75.9% | 75.4% | +0.005 | -0.013 to +0.023 | $+92.70 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1232 | 32.5% | 29.5% | +0.031 | +0.009 to +0.053 | $+378.91 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 101 | 86.1% | 71.9% | +0.142 | +0.074 to +0.211 | $+143.63 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1647 vs market 0.1662 -> **model is sharper**

## 2:00 left (1893 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1762 | 60.1% | 58.6% | +0.015 | -0.002 to +0.032 | $+261.17 | NO EDGE |
| Lean (bet the side BTC is on now) | 1721 | 81.4% | 80.4% | +0.010 | -0.008 to +0.027 | $+167.33 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1429 | 20.9% | 19.6% | +0.013 | -0.004 to +0.030 | $+184.37 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 52 | 84.6% | 72.5% | +0.121 | +0.021 to +0.221 | $+62.79 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1300 vs market 0.1288 -> **market is sharper**

## 1:00 left (1865 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1379 | 48.6% | 45.9% | +0.027 | +0.011 to +0.043 | $+371.70 | PASSES |
| Lean (bet the side BTC is on now) | 1129 | 84.6% | 81.3% | +0.033 | +0.013 to +0.053 | $+375.54 | PASSES |
| Edge (model beats the ask by 3c+) | 1668 | 14.1% | 11.5% | +0.027 | +0.014 to +0.039 | $+445.52 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0885 vs market 0.0920 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1969, bias $-0.02, sd $0.37 (set BASIS_SD near 0)
- spot at open: n=1968, bias $-5.61, sd $21.90 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2173 | 1100 | 55% | 56% |
| 60%-70% | 2022 | 1202 | 65% | 70% |
| 70%-80% | 1706 | 1126 | 75% | 80% |
| 80%-90% | 3431 | 1464 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1921 | 9163 | 0.1566 | 0.1582 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1969 (1921 with decision logging, v16+)
- Markets with a signal: 698
- Alerts attempted: 316 · delivered: 310 · delivery failed: 6
- Simulated fills (quote available, size not verified): 100
- Expired alerts: 210 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 274 markets, would have won 176, +116.40 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 148 markets, would have won 112, +332.62 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 277/310 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1976 · valid comparisons: 1871
- Missing/untrusted: 41 sampling gaps (>6s hole or <20 samples), 64 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.86, typical gap $5.05, worst $23.86
- Coinbase would have named the wrong winner: 69/1871 (3.7%)
- Rounds settling within $10 of the target: 254, wrong winner 65 (26%)
- Rounds settling within $25 of the target: 626, wrong winner 69 (11%)
- Rounds settling within $50 of the target: 1074, wrong winner 69 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 310 (goal: 300)
- Simulated paper trades: 100 · no-trade (expired/unconfirmed): 210
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 42/100 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -127.91 at $10 a trade · max drawdown: -184.12

## Ticket speed (measured, not assumed)

- Tickets: 316
- Coinbase trade -> we received it: median 1023 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1563 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 154/310 | 156 | 0 | -22.02 |
| 10s | 145/310 | 165 | 0 | -57.13 |
| 20s | 131/310 | 179 | 0 | -54.14 |
| 30s | 100/310 | 210 | 0 | -127.91 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 180 · loops: 296936 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

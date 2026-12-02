# polybot report

Updated 2026-12-02 13:01 UTC | 9615 checkpoints logged | 9294 graded | 1958 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1910 settled rounds observed · 316 alerts (310 delivered) · **100 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 68/1860 valid rounds (3.7%) where Coinbase points at the wrong winner · missing 105
2. **Model vs market accuracy (Brier, lower is better):** model 0.1561 vs market 0.1577 on 1910 rounds -> model sharper
3. **Simulated profit after fees:** -127.91 on 100 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.55 to +0.99
4. **Quote available at simulated tap (size not verified):** 5s 154/310 · 10s 145/310 · 20s 131/310 · 30s 100/310
5. **Max drawdown:** -184.12
6. **Loop health and missing data:** 179 runs, stalls over 5s 20/295286 loops, longest BTC price gap 21.8s · checks with no market quote 223/9343 (book fallback used 3863) · bad close samples 41 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 100/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 100/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 184/310 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 100 tickets at every delay (right 42/100): 5s -144.10 · 10s -146.08 · 20s -140.74 · 30s -127.91. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 54, of which right 34/54. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1797 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1794 | 67.8% | 65.8% | +0.020 | -0.001 to +0.041 | $+364.01 | NO EDGE |
| Lean (bet the side BTC is on now) | 1797 | 67.8% | 67.9% | -0.001 | -0.022 to +0.020 | $-18.10 | NO EDGE |
| Edge (model beats the ask by 3c+) | 972 | 45.8% | 40.2% | +0.056 | +0.028 to +0.084 | $+545.29 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 428 | 62.9% | 51.6% | +0.113 | +0.067 to +0.158 | $+483.06 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2023 vs market 0.2074 -> **model is sharper**

## 3:30 left (1877 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1868 | 65.3% | 64.5% | +0.008 | -0.011 to +0.028 | $+157.71 | NO EDGE |
| Lean (bet the side BTC is on now) | 1874 | 72.2% | 72.2% | +0.000 | -0.019 to +0.020 | $+3.54 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1115 | 36.4% | 33.7% | +0.027 | +0.002 to +0.052 | $+296.94 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 203 | 54.7% | 50.6% | +0.041 | -0.026 to +0.108 | $+82.58 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1845 vs market 0.1848 -> **model is sharper**

## 3:00 left (1882 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1866 | 66.8% | 63.6% | +0.032 | +0.014 to +0.051 | $+603.19 | PASSES |
| Lean (bet the side BTC is on now) | 1868 | 76.0% | 75.4% | +0.006 | -0.012 to +0.024 | $+112.23 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1227 | 32.6% | 29.5% | +0.031 | +0.009 to +0.053 | $+378.06 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 101 | 86.1% | 71.9% | +0.142 | +0.074 to +0.211 | $+143.63 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1641 vs market 0.1657 -> **model is sharper**

## 2:00 left (1883 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1752 | 60.2% | 58.6% | +0.016 | -0.001 to +0.033 | $+276.22 | NO EDGE |
| Lean (bet the side BTC is on now) | 1711 | 81.5% | 80.4% | +0.011 | -0.006 to +0.029 | $+193.95 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1421 | 20.8% | 19.6% | +0.012 | -0.005 to +0.029 | $+167.50 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 52 | 84.6% | 72.5% | +0.121 | +0.021 to +0.221 | $+62.79 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1291 vs market 0.1277 -> **market is sharper**

## 1:00 left (1855 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1374 | 48.4% | 45.8% | +0.026 | +0.009 to +0.042 | $+354.07 | PASSES |
| Lean (bet the side BTC is on now) | 1124 | 84.7% | 81.3% | +0.034 | +0.014 to +0.054 | $+383.10 | PASSES |
| Edge (model beats the ask by 3c+) | 1659 | 14.2% | 11.4% | +0.027 | +0.015 to +0.040 | $+452.56 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0882 vs market 0.0919 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1958, bias $-0.02, sd $0.37 (set BASIS_SD near 0)
- spot at open: n=1957, bias $-5.58, sd $21.91 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2169 | 1098 | 55% | 56% |
| 60%-70% | 2010 | 1194 | 65% | 70% |
| 70%-80% | 1692 | 1118 | 75% | 80% |
| 80%-90% | 3412 | 1455 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1910 | 9114 | 0.1561 | 0.1577 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1958 (1910 with decision logging, v16+)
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

- Rounds with a logged close: 1965 · valid comparisons: 1860
- Missing/untrusted: 41 sampling gaps (>6s hole or <20 samples), 64 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.84, typical gap $5.06, worst $23.86
- Coinbase would have named the wrong winner: 68/1860 (3.7%)
- Rounds settling within $10 of the target: 253, wrong winner 64 (25%)
- Rounds settling within $25 of the target: 623, wrong winner 68 (11%)
- Rounds settling within $50 of the target: 1068, wrong winner 68 (6%)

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

- Runs: 179 · loops: 295286 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

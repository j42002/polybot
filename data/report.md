# polybot report

Updated 2026-12-02 01:57 UTC | 8990 checkpoints logged | 8687 graded | 1830 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1782 settled rounds observed · 309 alerts (303 delivered) · **97 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 64/1736 valid rounds (3.7%) where Coinbase points at the wrong winner · missing 97
2. **Model vs market accuracy (Brier, lower is better):** model 0.1566 vs market 0.1588 on 1782 rounds -> model sharper
3. **Simulated profit after fees:** -114.66 on 97 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.50 to +1.13
4. **Quote available at simulated tap (size not verified):** 5s 150/303 · 10s 141/303 · 20s 127/303 · 30s 97/303
5. **Max drawdown:** -167.79
6. **Loop health and missing data:** 167 runs, stalls over 5s 20/275486 loops, longest BTC price gap 21.8s · checks with no market quote 204/8718 (book fallback used 3586) · bad close samples 38 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 97/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 97/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 181/303 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 97 tickets at every delay (right 41/97): 5s -132.82 · 10s -134.80 · 20s -127.62 · 30s -114.66. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 53, of which right 33/53. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1687 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1684 | 67.5% | 65.5% | +0.020 | -0.002 to +0.042 | $+334.04 | NO EDGE |
| Lean (bet the side BTC is on now) | 1687 | 67.4% | 67.7% | -0.003 | -0.025 to +0.019 | $-45.60 | NO EDGE |
| Edge (model beats the ask by 3c+) | 914 | 47.2% | 41.0% | +0.062 | +0.033 to +0.091 | $+566.59 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 413 | 63.9% | 51.7% | +0.122 | +0.076 to +0.168 | $+503.98 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2099 -> **model is sharper**

## 3:30 left (1752 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1744 | 65.7% | 64.4% | +0.012 | -0.008 to +0.032 | $+213.10 | NO EDGE |
| Lean (bet the side BTC is on now) | 1750 | 71.9% | 71.9% | -0.000 | -0.021 to +0.020 | $-7.70 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1039 | 37.5% | 34.4% | +0.031 | +0.005 to +0.057 | $+322.51 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 195 | 55.9% | 50.8% | +0.051 | -0.017 to +0.120 | $+100.21 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1855 vs market 0.1866 -> **model is sharper**

## 3:00 left (1757 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1744 | 67.4% | 63.5% | +0.039 | +0.020 to +0.058 | $+678.69 | PASSES |
| Lean (bet the side BTC is on now) | 1746 | 75.7% | 75.2% | +0.005 | -0.014 to +0.024 | $+82.75 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1132 | 33.2% | 29.9% | +0.033 | +0.010 to +0.056 | $+375.09 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 98 | 86.7% | 71.8% | +0.149 | +0.081 to +0.217 | $+146.09 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1642 vs market 0.1665 -> **model is sharper**

## 2:00 left (1758 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1639 | 60.1% | 58.5% | +0.016 | -0.002 to +0.033 | $+260.24 | NO EDGE |
| Lean (bet the side BTC is on now) | 1603 | 81.4% | 80.2% | +0.012 | -0.006 to +0.030 | $+192.65 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1322 | 21.6% | 20.1% | +0.015 | -0.003 to +0.033 | $+199.04 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 49 | 87.8% | 72.6% | +0.151 | +0.058 to +0.244 | $+74.09 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1292 vs market 0.1279 -> **market is sharper**

## 1:00 left (1733 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1289 | 48.4% | 45.8% | +0.026 | +0.009 to +0.043 | $+334.06 | PASSES |
| Lean (bet the side BTC is on now) | 1061 | 84.9% | 81.4% | +0.035 | +0.015 to +0.056 | $+372.67 | PASSES |
| Edge (model beats the ask by 3c+) | 1546 | 14.0% | 11.3% | +0.027 | +0.014 to +0.040 | $+419.65 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0876 vs market 0.0919 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1830, bias $-0.02, sd $0.38 (set BASIS_SD near 0)
- spot at open: n=1829, bias $-5.79, sd $22.21 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2042 | 1034 | 55% | 56% |
| 60%-70% | 1884 | 1120 | 65% | 69% |
| 70%-80% | 1585 | 1043 | 75% | 81% |
| 80%-90% | 3165 | 1355 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1782 | 8507 | 0.1566 | 0.1588 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1830 (1782 with decision logging, v16+)
- Markets with a signal: 672
- Alerts attempted: 309 · delivered: 303 · delivery failed: 6
- Simulated fills (quote available, size not verified): 97
- Expired alerts: 206 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 260 markets, would have won 171, +143.02 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 142 markets, would have won 111, +354.62 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 17 markets, would have won 12, +15.00 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 270/303 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1833 · valid comparisons: 1736
- Missing/untrusted: 38 sampling gaps (>6s hole or <20 samples), 59 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.00, typical gap $5.08, worst $23.86
- Coinbase would have named the wrong winner: 64/1736 (3.7%)
- Rounds settling within $10 of the target: 235, wrong winner 60 (26%)
- Rounds settling within $25 of the target: 591, wrong winner 64 (11%)
- Rounds settling within $50 of the target: 1003, wrong winner 64 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 303 (goal: 300)
- Simulated paper trades: 97 · no-trade (expired/unconfirmed): 206
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 41/97 = 42% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -114.66 at $10 a trade · max drawdown: -167.79

## Ticket speed (measured, not assumed)

- Tickets: 309
- Coinbase trade -> we received it: median 1027 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1556 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 150/303 | 153 | 0 | -25.17 |
| 10s | 141/303 | 162 | 0 | -60.28 |
| 20s | 127/303 | 176 | 0 | -55.45 |
| 30s | 97/303 | 206 | 0 | -114.66 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 167 · loops: 275486 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

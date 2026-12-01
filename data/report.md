# polybot report

Updated 2026-12-01 15:48 UTC | 8419 checkpoints logged | 8142 graded | 1714 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1666 settled rounds observed · 289 alerts (283 delivered) · **94 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 62/1624 valid rounds (3.8%) where Coinbase points at the wrong winner · missing 89
2. **Model vs market accuracy (Brier, lower is better):** model 0.1580 vs market 0.1603 on 1666 rounds -> model sharper
3. **Simulated profit after fees:** -109.39 on 94 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -3.51 to +1.18
4. **Quote available at simulated tap (size not verified):** 5s 144/283 · 10s 136/283 · 20s 122/283 · 30s 94/283
5. **Max drawdown:** -157.53
6. **Loop health and missing data:** 156 runs, stalls over 5s 20/257338 loops, longest BTC price gap 21.8s · checks with no market quote 182/8147 (book fallback used 3355) · bad close samples 36 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 94/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 94/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 167/283 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 94 tickets at every delay (right 40/94): 5s -128.45 · 10s -130.46 · 20s -122.58 · 30s -109.39. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 50, of which right 31/50. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1586 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1583 | 67.6% | 65.6% | +0.020 | -0.003 to +0.042 | $+310.30 | NO EDGE |
| Lean (bet the side BTC is on now) | 1586 | 67.5% | 67.7% | -0.002 | -0.025 to +0.020 | $-36.18 | NO EDGE |
| Edge (model beats the ask by 3c+) | 866 | 47.3% | 41.0% | +0.063 | +0.033 to +0.093 | $+546.76 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 393 | 63.6% | 51.6% | +0.120 | +0.072 to +0.167 | $+470.36 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2048 vs market 0.2107 -> **model is sharper**

## 3:30 left (1641 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1633 | 65.3% | 64.2% | +0.011 | -0.010 to +0.032 | $+180.84 | NO EDGE |
| Lean (bet the side BTC is on now) | 1639 | 71.2% | 71.8% | -0.006 | -0.027 to +0.015 | $-103.15 | NO EDGE |
| Edge (model beats the ask by 3c+) | 977 | 38.3% | 34.7% | +0.036 | +0.009 to +0.063 | $+348.07 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 184 | 55.4% | 51.0% | +0.044 | -0.026 to +0.114 | $+81.42 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1872 vs market 0.1886 -> **model is sharper**

## 3:00 left (1645 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1633 | 66.9% | 63.1% | +0.038 | +0.018 to +0.058 | $+620.12 | PASSES |
| Lean (bet the side BTC is on now) | 1635 | 75.2% | 74.9% | +0.003 | -0.017 to +0.023 | $+46.08 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1059 | 33.5% | 30.2% | +0.033 | +0.010 to +0.057 | $+353.56 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 93 | 86.0% | 71.9% | +0.141 | +0.070 to +0.213 | $+131.59 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1686 -> **model is sharper**

## 2:00 left (1647 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1540 | 60.2% | 58.6% | +0.016 | -0.002 to +0.034 | $+252.44 | NO EDGE |
| Lean (bet the side BTC is on now) | 1507 | 81.4% | 80.1% | +0.013 | -0.005 to +0.032 | $+200.89 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1239 | 22.0% | 20.4% | +0.016 | -0.002 to +0.035 | $+202.33 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 46 | 87.0% | 72.9% | +0.141 | +0.042 to +0.239 | $+64.71 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1304 vs market 0.1293 -> **market is sharper**

## 1:00 left (1623 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1209 | 48.6% | 46.2% | +0.024 | +0.007 to +0.042 | $+292.11 | PASSES |
| Lean (bet the side BTC is on now) | 999 | 84.7% | 81.2% | +0.035 | +0.014 to +0.057 | $+352.51 | PASSES |
| Edge (model beats the ask by 3c+) | 1444 | 14.0% | 11.4% | +0.026 | +0.013 to +0.039 | $+375.09 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0888 vs market 0.0928 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1714, bias $-0.02, sd $0.39 (set BASIS_SD near 0)
- spot at open: n=1713, bias $-6.01, sd $22.33 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1924 | 975 | 55% | 56% |
| 60%-70% | 1783 | 1059 | 65% | 69% |
| 70%-80% | 1494 | 983 | 75% | 80% |
| 80%-90% | 2930 | 1259 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1666 | 7962 | 0.158 | 0.1603 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1714 (1666 with decision logging, v16+)
- Markets with a signal: 637
- Alerts attempted: 289 · delivered: 283 · delivery failed: 6
- Simulated fills (quote available, size not verified): 94
- Expired alerts: 189 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 249 markets, would have won 164, +140.92 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 134 markets, would have won 103, +318.65 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 17 markets, would have won 12, +15.00 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 252/283 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1713 · valid comparisons: 1624
- Missing/untrusted: 36 sampling gaps (>6s hole or <20 samples), 53 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.11, typical gap $5.15, worst $23.86
- Coinbase would have named the wrong winner: 62/1624 (3.8%)
- Rounds settling within $10 of the target: 222, wrong winner 58 (26%)
- Rounds settling within $25 of the target: 562, wrong winner 62 (11%)
- Rounds settling within $50 of the target: 946, wrong winner 62 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 283 (goal: 300)
- Simulated paper trades: 94 · no-trade (expired/unconfirmed): 189
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 40/94 = 43% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -109.39 at $10 a trade · max drawdown: -157.53

## Ticket speed (measured, not assumed)

- Tickets: 289
- Coinbase trade -> we received it: median 1027 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 240)
- Decision -> Discord accepted: median 1547 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 144/283 | 139 | 0 | -27.53 |
| 10s | 136/283 | 147 | 0 | -54.92 |
| 20s | 122/283 | 161 | 0 | -49.39 |
| 30s | 94/283 | 189 | 0 | -109.39 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 156 · loops: 257338 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

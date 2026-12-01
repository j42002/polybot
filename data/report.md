# polybot report

Updated 2026-12-01 14:52 UTC | 8366 checkpoints logged | 8085 graded | 1702 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1654 settled rounds observed · 287 alerts (281 delivered) · **94 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 61/1612 valid rounds (3.8%) where Coinbase points at the wrong winner · missing 90
2. **Model vs market accuracy (Brier, lower is better):** model 0.1582 vs market 0.1604 on 1654 rounds -> model sharper
3. **Simulated profit after fees:** -109.39 on 94 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -3.51 to +1.18
4. **Quote available at simulated tap (size not verified):** 5s 144/281 · 10s 136/281 · 20s 122/281 · 30s 94/281
5. **Max drawdown:** -157.53
6. **Loop health and missing data:** 155 runs, stalls over 5s 20/255688 loops, longest BTC price gap 21.8s · checks with no market quote 181/8094 (book fallback used 3322) · bad close samples 36 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 94/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 94/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 165/281 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 94 tickets at every delay (right 40/94): 5s -128.45 · 10s -130.46 · 20s -122.58 · 30s -109.39. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 50, of which right 31/50. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1575 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1572 | 67.6% | 65.6% | +0.020 | -0.003 to +0.042 | $+310.92 | NO EDGE |
| Lean (bet the side BTC is on now) | 1575 | 67.4% | 67.7% | -0.003 | -0.025 to +0.020 | $-39.87 | NO EDGE |
| Edge (model beats the ask by 3c+) | 861 | 47.4% | 41.1% | +0.063 | +0.033 to +0.093 | $+542.46 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 392 | 63.5% | 51.6% | +0.119 | +0.071 to +0.167 | $+466.29 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2049 vs market 0.2108 -> **model is sharper**

## 3:30 left (1629 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1621 | 65.3% | 64.3% | +0.010 | -0.011 to +0.031 | $+167.38 | NO EDGE |
| Lean (bet the side BTC is on now) | 1627 | 71.1% | 71.8% | -0.007 | -0.028 to +0.014 | $-116.43 | NO EDGE |
| Edge (model beats the ask by 3c+) | 971 | 38.2% | 34.8% | +0.034 | +0.007 to +0.061 | $+334.44 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 183 | 55.2% | 51.0% | +0.042 | -0.029 to +0.112 | $+75.96 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1875 vs market 0.1888 -> **model is sharper**

## 3:00 left (1633 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1621 | 66.7% | 63.0% | +0.037 | +0.018 to +0.057 | $+605.60 | PASSES |
| Lean (bet the side BTC is on now) | 1623 | 75.2% | 74.9% | +0.003 | -0.017 to +0.023 | $+42.25 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1051 | 33.6% | 30.2% | +0.034 | +0.010 to +0.058 | $+354.42 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 92 | 85.9% | 71.8% | +0.141 | +0.069 to +0.213 | $+129.74 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1665 vs market 0.1691 -> **model is sharper**

## 2:00 left (1636 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1531 | 60.3% | 58.6% | +0.017 | -0.001 to +0.035 | $+260.34 | NO EDGE |
| Lean (bet the side BTC is on now) | 1498 | 81.5% | 80.0% | +0.015 | -0.004 to +0.033 | $+219.15 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1228 | 22.0% | 20.5% | +0.015 | -0.003 to +0.034 | $+187.28 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 46 | 87.0% | 72.9% | +0.141 | +0.042 to +0.239 | $+64.71 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1302 vs market 0.1288 -> **market is sharper**

## 1:00 left (1612 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1200 | 48.7% | 46.3% | +0.024 | +0.007 to +0.042 | $+289.23 | PASSES |
| Lean (bet the side BTC is on now) | 992 | 84.6% | 81.2% | +0.034 | +0.012 to +0.055 | $+335.68 | PASSES |
| Edge (model beats the ask by 3c+) | 1434 | 13.9% | 11.4% | +0.026 | +0.012 to +0.039 | $+369.71 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0889 vs market 0.0927 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1702, bias $-0.02, sd $0.40 (set BASIS_SD near 0)
- spot at open: n=1701, bias $-5.95, sd $22.11 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1907 | 969 | 55% | 55% |
| 60%-70% | 1772 | 1049 | 65% | 69% |
| 70%-80% | 1488 | 978 | 75% | 80% |
| 80%-90% | 2907 | 1250 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1654 | 7905 | 0.1582 | 0.1604 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1702 (1654 with decision logging, v16+)
- Markets with a signal: 634
- Alerts attempted: 287 · delivered: 281 · delivery failed: 6
- Simulated fills (quote available, size not verified): 94
- Expired alerts: 187 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 248 markets, would have won 163, +139.07 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 134 markets, would have won 103, +318.65 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 17 markets, would have won 12, +15.00 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 250/281 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1702 · valid comparisons: 1612
- Missing/untrusted: 36 sampling gaps (>6s hole or <20 samples), 54 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.10, typical gap $5.16, worst $23.86
- Coinbase would have named the wrong winner: 61/1612 (3.8%)
- Rounds settling within $10 of the target: 221, wrong winner 57 (26%)
- Rounds settling within $25 of the target: 560, wrong winner 61 (11%)
- Rounds settling within $50 of the target: 944, wrong winner 61 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 281 (goal: 300)
- Simulated paper trades: 94 · no-trade (expired/unconfirmed): 187
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 40/94 = 43% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -109.39 at $10 a trade · max drawdown: -157.53

## Ticket speed (measured, not assumed)

- Tickets: 287
- Coinbase trade -> we received it: median 1023 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 240)
- Decision -> Discord accepted: median 1547 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 144/281 | 137 | 0 | -27.53 |
| 10s | 136/281 | 145 | 0 | -54.92 |
| 20s | 122/281 | 159 | 0 | -49.39 |
| 30s | 94/281 | 187 | 0 | -109.39 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 155 · loops: 255688 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

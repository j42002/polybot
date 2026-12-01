---
polybot_auto: true
updated: 2026-12-01 06:05 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-01 05:39 UTC | 7852 checkpoints logged | 7579 graded | 1597 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1549 settled rounds observed · 275 alerts (270 delivered) · **89 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 59/1511 valid rounds (3.9%) where Coinbase points at the wrong winner · missing 82
2. **Model vs market accuracy (Brier, lower is better):** model 0.1579 vs market 0.1598 on 1549 rounds -> model sharper
3. **Simulated profit after fees:** -109.40 on 89 trades of $10 · win rate 43% vs break-even 46%, 95% range per trade -3.62 to +1.16
4. **Quote available at simulated tap (size not verified):** 5s 137/270 · 10s 131/270 · 20s 117/270 · 30s 89/270
5. **Max drawdown:** -157.53
6. **Loop health and missing data:** 145 runs, stalls over 5s 19/239194 loops, longest BTC price gap 21.8s · checks with no market quote 176/7580 (book fallback used 3091) · bad close samples 34 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 89/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 89/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 156/269 delivered alerts (58%) vs average break-even 51% at the alert price.
- Same 89 tickets at every delay (right 38/89): 5s -131.04 · 10s -133.05 · 20s -122.00 · 30s -109.40. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 47, of which right 28/47. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1476 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1473 | 68.0% | 65.3% | +0.026 | +0.003 to +0.050 | $+387.69 | PASSES |
| Lean (bet the side BTC is on now) | 1476 | 67.6% | 67.4% | +0.002 | -0.021 to +0.026 | $+33.98 | NO EDGE |
| Edge (model beats the ask by 3c+) | 809 | 48.1% | 41.7% | +0.064 | +0.033 to +0.095 | $+519.96 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 377 | 63.7% | 51.7% | +0.119 | +0.071 to +0.168 | $+450.48 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2034 vs market 0.2099 -> **model is sharper**

## 3:30 left (1526 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1518 | 65.4% | 64.2% | +0.012 | -0.010 to +0.034 | $+184.41 | NO EDGE |
| Lean (bet the side BTC is on now) | 1524 | 71.1% | 71.6% | -0.005 | -0.026 to +0.017 | $-69.60 | NO EDGE |
| Edge (model beats the ask by 3c+) | 904 | 38.3% | 35.2% | +0.031 | +0.003 to +0.059 | $+277.32 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 176 | 54.5% | 51.0% | +0.035 | -0.037 to +0.107 | $+62.12 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1873 vs market 0.1880 -> **model is sharper**

## 3:00 left (1531 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1519 | 66.1% | 63.0% | +0.031 | +0.011 to +0.052 | $+476.64 | PASSES |
| Lean (bet the side BTC is on now) | 1521 | 75.2% | 74.7% | +0.005 | -0.016 to +0.026 | $+74.84 | NO EDGE |
| Edge (model beats the ask by 3c+) | 985 | 33.8% | 30.7% | +0.031 | +0.007 to +0.056 | $+309.64 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 88 | 85.2% | 71.9% | +0.133 | +0.058 to +0.208 | $+117.17 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1670 vs market 0.1694 -> **model is sharper**

## 2:00 left (1535 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1440 | 60.1% | 58.3% | +0.019 | +0.000 to +0.037 | $+269.34 | PASSES |
| Lean (bet the side BTC is on now) | 1408 | 81.5% | 79.8% | +0.016 | -0.003 to +0.035 | $+229.55 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1156 | 22.2% | 20.8% | +0.015 | -0.004 to +0.034 | $+168.60 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 44 | 86.4% | 73.0% | +0.134 | +0.032 to +0.236 | $+58.89 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1300 vs market 0.1285 -> **market is sharper**

## 1:00 left (1511 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1129 | 48.8% | 46.7% | +0.021 | +0.003 to +0.040 | $+241.93 | PASSES |
| Lean (bet the side BTC is on now) | 935 | 84.6% | 81.1% | +0.035 | +0.013 to +0.057 | $+323.84 | PASSES |
| Edge (model beats the ask by 3c+) | 1342 | 13.9% | 11.6% | +0.023 | +0.010 to +0.037 | $+314.08 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0895 vs market 0.0919 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1597, bias $-0.02, sd $0.41 (set BASIS_SD near 0)
- spot at open: n=1596, bias $-6.14, sd $22.37 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1800 | 913 | 55% | 56% |
| 60%-70% | 1659 | 981 | 65% | 69% |
| 70%-80% | 1402 | 920 | 75% | 80% |
| 80%-90% | 2707 | 1166 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1549 | 7399 | 0.1579 | 0.1598 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1597 (1549 with decision logging, v16+)
- Markets with a signal: 608
- Alerts attempted: 275 · delivered: 270 · delivery failed: 5
- Simulated fills (quote available, size not verified): 89
- Expired alerts: 181 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 241 markets, would have won 157, +124.50 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 129 markets, would have won 99, +304.20 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 14 markets, would have won 11, +24.76 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 241/270 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1593 · valid comparisons: 1511
- Missing/untrusted: 34 sampling gaps (>6s hole or <20 samples), 48 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.27, typical gap $5.22, worst $23.86
- Coinbase would have named the wrong winner: 59/1511 (3.9%)
- Rounds settling within $10 of the target: 208, wrong winner 55 (26%)
- Rounds settling within $25 of the target: 533, wrong winner 59 (11%)
- Rounds settling within $50 of the target: 891, wrong winner 59 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 269 (goal: 300)
- Simulated paper trades: 89 · no-trade (expired/unconfirmed): 180
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 38/89 = 43% vs break-even 46.0% (price paid + fee)
- Paper P&L after fees: -109.40 at $10 a trade · max drawdown: -157.53

## Ticket speed (measured, not assumed)

- Tickets: 275
- Coinbase trade -> we received it: median 1027 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 240)
- Decision -> Discord accepted: median 1547 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 136/269 | 133 | 0 | -58.31 |
| 10s | 130/269 | 139 | 0 | -64.35 |
| 20s | 116/269 | 153 | 0 | -55.65 |
| 30s | 89/269 | 180 | 0 | -109.40 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 145 · loops: 239194 · loops over 5s: 19 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

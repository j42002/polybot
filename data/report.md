# polybot report

Updated 2026-12-01 22:15 UTC | 8781 checkpoints logged | 8489 graded | 1787 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1739 settled rounds observed · 300 alerts (294 delivered) · **97 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 64/1693 valid rounds (3.8%) where Coinbase points at the wrong winner · missing 96
2. **Model vs market accuracy (Brier, lower is better):** model 0.1569 vs market 0.1591 on 1739 rounds -> model sharper
3. **Simulated profit after fees:** -114.66 on 97 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.50 to +1.13
4. **Quote available at simulated tap (size not verified):** 5s 148/294 · 10s 140/294 · 20s 126/294 · 30s 97/294
5. **Max drawdown:** -167.79
6. **Loop health and missing data:** 163 runs, stalls over 5s 20/268887 loops, longest BTC price gap 21.8s · checks with no market quote 195/8509 (book fallback used 3506) · bad close samples 38 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 97/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 97/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 173/294 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 97 tickets at every delay (right 41/97): 5s -132.82 · 10s -134.80 · 20s -127.62 · 30s -114.66. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 51, of which right 31/51. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1648 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1645 | 67.5% | 65.6% | +0.019 | -0.003 to +0.041 | $+305.03 | NO EDGE |
| Lean (bet the side BTC is on now) | 1648 | 67.5% | 67.7% | -0.002 | -0.024 to +0.020 | $-31.32 | NO EDGE |
| Edge (model beats the ask by 3c+) | 897 | 46.7% | 40.9% | +0.058 | +0.029 to +0.088 | $+522.64 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 403 | 63.3% | 51.7% | +0.116 | +0.069 to +0.163 | $+467.65 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2096 -> **model is sharper**

## 3:30 left (1712 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1704 | 65.3% | 64.3% | +0.010 | -0.011 to +0.030 | $+163.94 | NO EDGE |
| Lean (bet the side BTC is on now) | 1710 | 71.6% | 71.9% | -0.003 | -0.023 to +0.018 | $-45.57 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1016 | 37.6% | 34.6% | +0.030 | +0.004 to +0.057 | $+307.14 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 191 | 55.5% | 50.9% | +0.046 | -0.023 to +0.115 | $+87.93 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1861 vs market 0.1870 -> **model is sharper**

## 3:00 left (1717 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1704 | 67.3% | 63.5% | +0.038 | +0.018 to +0.057 | $+641.02 | PASSES |
| Lean (bet the side BTC is on now) | 1706 | 75.4% | 75.1% | +0.003 | -0.016 to +0.022 | $+52.14 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1103 | 33.0% | 29.9% | +0.031 | +0.008 to +0.054 | $+339.59 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 95 | 86.3% | 72.0% | +0.144 | +0.074 to +0.213 | $+136.34 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1650 vs market 0.1672 -> **model is sharper**

## 2:00 left (1719 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1607 | 60.1% | 58.5% | +0.016 | -0.001 to +0.034 | $+258.65 | NO EDGE |
| Lean (bet the side BTC is on now) | 1571 | 81.4% | 80.2% | +0.012 | -0.006 to +0.030 | $+192.69 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1293 | 21.7% | 20.2% | +0.016 | -0.002 to +0.034 | $+203.38 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 48 | 87.5% | 72.7% | +0.148 | +0.053 to +0.242 | $+70.91 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1294 vs market 0.1284 -> **market is sharper**

## 1:00 left (1693 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1260 | 48.7% | 46.0% | +0.026 | +0.009 to +0.044 | $+332.67 | PASSES |
| Lean (bet the side BTC is on now) | 1041 | 84.9% | 81.3% | +0.036 | +0.015 to +0.057 | $+376.43 | PASSES |
| Edge (model beats the ask by 3c+) | 1508 | 14.1% | 11.4% | +0.027 | +0.014 to +0.040 | $+407.06 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0876 vs market 0.0920 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1787, bias $-0.02, sd $0.39 (set BASIS_SD near 0)
- spot at open: n=1786, bias $-6.01, sd $22.24 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1998 | 1014 | 55% | 56% |
| 60%-70% | 1846 | 1098 | 65% | 69% |
| 70%-80% | 1558 | 1025 | 75% | 80% |
| 80%-90% | 3076 | 1318 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1739 | 8309 | 0.1569 | 0.1591 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1787 (1739 with decision logging, v16+)
- Markets with a signal: 656
- Alerts attempted: 300 · delivered: 294 · delivery failed: 6
- Simulated fills (quote available, size not verified): 97
- Expired alerts: 197 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 255 markets, would have won 167, +131.80 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 138 markets, would have won 107, +337.52 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 17 markets, would have won 12, +15.00 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 261/294 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1789 · valid comparisons: 1693
- Missing/untrusted: 38 sampling gaps (>6s hole or <20 samples), 58 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.08, typical gap $5.10, worst $23.86
- Coinbase would have named the wrong winner: 64/1693 (3.8%)
- Rounds settling within $10 of the target: 231, wrong winner 60 (26%)
- Rounds settling within $25 of the target: 582, wrong winner 64 (11%)
- Rounds settling within $50 of the target: 983, wrong winner 64 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 294 (goal: 300)
- Simulated paper trades: 97 · no-trade (expired/unconfirmed): 197
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 41/97 = 42% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -114.66 at $10 a trade · max drawdown: -167.79

## Ticket speed (measured, not assumed)

- Tickets: 300
- Coinbase trade -> we received it: median 1027 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1553 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 148/294 | 146 | 0 | -42.45 |
| 10s | 140/294 | 154 | 0 | -69.81 |
| 20s | 126/294 | 168 | 0 | -64.98 |
| 30s | 97/294 | 197 | 0 | -114.66 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 163 · loops: 268887 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

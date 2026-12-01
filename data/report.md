# polybot report

Updated 2026-12-01 20:25 UTC | 8681 checkpoints logged | 8396 graded | 1767 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1719 settled rounds observed · 298 alerts (292 delivered) · **96 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 64/1674 valid rounds (3.8%) where Coinbase points at the wrong winner · missing 93
2. **Model vs market accuracy (Brier, lower is better):** model 0.1575 vs market 0.1598 on 1719 rounds -> model sharper
3. **Simulated profit after fees:** -103.93 on 96 trades of $10 · win rate 43% vs break-even 46%, 95% range per trade -3.41 to +1.25
4. **Quote available at simulated tap (size not verified):** 5s 147/292 · 10s 139/292 · 20s 125/292 · 30s 96/292
5. **Max drawdown:** -167.79
6. **Loop health and missing data:** 161 runs, stalls over 5s 20/265587 loops, longest BTC price gap 21.8s · checks with no market quote 188/8409 (book fallback used 3466) · bad close samples 38 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 96/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 96/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 172/292 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 96 tickets at every delay (right 41/96): 5s -122.32 · 10s -124.30 · 20s -117.12 · 30s -103.93. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 51, of which right 31/51. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1632 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1629 | 67.5% | 65.6% | +0.019 | -0.003 to +0.041 | $+308.42 | NO EDGE |
| Lean (bet the side BTC is on now) | 1632 | 67.6% | 67.7% | -0.001 | -0.024 to +0.021 | $-23.34 | NO EDGE |
| Edge (model beats the ask by 3c+) | 889 | 46.9% | 41.0% | +0.060 | +0.030 to +0.089 | $+529.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 401 | 63.3% | 51.7% | +0.117 | +0.070 to +0.164 | $+468.32 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2098 -> **model is sharper**

## 3:30 left (1694 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1686 | 65.1% | 64.2% | +0.009 | -0.012 to +0.029 | $+147.99 | NO EDGE |
| Lean (bet the side BTC is on now) | 1692 | 71.4% | 71.8% | -0.004 | -0.025 to +0.016 | $-75.33 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1003 | 37.8% | 34.6% | +0.031 | +0.005 to +0.058 | $+315.26 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 189 | 55.6% | 50.8% | +0.047 | -0.022 to +0.116 | $+89.19 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1869 vs market 0.1879 -> **model is sharper**

## 3:00 left (1698 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1686 | 67.0% | 63.3% | +0.037 | +0.018 to +0.057 | $+630.88 | PASSES |
| Lean (bet the side BTC is on now) | 1688 | 75.2% | 75.0% | +0.002 | -0.018 to +0.022 | $+34.30 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1091 | 33.4% | 30.1% | +0.033 | +0.009 to +0.056 | $+357.29 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 95 | 86.3% | 72.0% | +0.144 | +0.074 to +0.213 | $+136.34 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1657 vs market 0.1682 -> **model is sharper**

## 2:00 left (1699 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1590 | 60.2% | 58.6% | +0.016 | -0.001 to +0.034 | $+258.88 | NO EDGE |
| Lean (bet the side BTC is on now) | 1555 | 81.4% | 80.1% | +0.013 | -0.005 to +0.031 | $+200.55 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1278 | 21.8% | 20.2% | +0.016 | -0.002 to +0.034 | $+203.70 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 47 | 87.2% | 72.6% | +0.146 | +0.049 to +0.243 | $+68.68 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1301 vs market 0.1292 -> **market is sharper**

## 1:00 left (1673 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1247 | 48.8% | 46.2% | +0.026 | +0.009 to +0.044 | $+327.72 | PASSES |
| Lean (bet the side BTC is on now) | 1032 | 84.9% | 81.2% | +0.037 | +0.016 to +0.057 | $+377.39 | PASSES |
| Edge (model beats the ask by 3c+) | 1489 | 14.2% | 11.5% | +0.027 | +0.014 to +0.040 | $+403.97 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0880 vs market 0.0925 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1767, bias $-0.02, sd $0.39 (set BASIS_SD near 0)
- spot at open: n=1766, bias $-6.07, sd $22.31 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1982 | 1005 | 55% | 55% |
| 60%-70% | 1833 | 1089 | 65% | 69% |
| 70%-80% | 1544 | 1016 | 75% | 80% |
| 80%-90% | 3026 | 1301 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1719 | 8216 | 0.1575 | 0.1598 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1767 (1719 with decision logging, v16+)
- Markets with a signal: 651
- Alerts attempted: 298 · delivered: 292 · delivery failed: 6
- Simulated fills (quote available, size not verified): 96
- Expired alerts: 196 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 253 markets, would have won 166, +136.10 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 137 markets, would have won 106, +333.25 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 17 markets, would have won 12, +15.00 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 260/292 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1767 · valid comparisons: 1674
- Missing/untrusted: 38 sampling gaps (>6s hole or <20 samples), 55 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.10, typical gap $5.12, worst $23.86
- Coinbase would have named the wrong winner: 64/1674 (3.8%)
- Rounds settling within $10 of the target: 229, wrong winner 60 (26%)
- Rounds settling within $25 of the target: 577, wrong winner 64 (11%)
- Rounds settling within $50 of the target: 973, wrong winner 64 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 292 (goal: 300)
- Simulated paper trades: 96 · no-trade (expired/unconfirmed): 196
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 41/96 = 43% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -103.93 at $10 a trade · max drawdown: -167.79

## Ticket speed (measured, not assumed)

- Tickets: 298
- Coinbase trade -> we received it: median 1027 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 240)
- Decision -> Discord accepted: median 1556 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 147/292 | 145 | 0 | -31.95 |
| 10s | 139/292 | 153 | 0 | -59.31 |
| 20s | 125/292 | 167 | 0 | -54.48 |
| 30s | 96/292 | 196 | 0 | -103.93 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 161 · loops: 265587 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

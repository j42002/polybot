# polybot report

Updated 2026-12-06 12:41 UTC | 14797 checkpoints logged | 14232 graded | 3011 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2963 settled rounds observed · 456 alerts (449 delivered) · **122 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 83/2860 valid rounds (2.9%) where Coinbase points at the wrong winner · missing 214
2. **Model vs market accuracy (Brier, lower is better):** model 0.1554 vs market 0.1586 on 2963 rounds -> model sharper
3. **Simulated profit after fees:** -163.64 on 122 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.39 to +0.70
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 122 trades at the live 0.11 coefficient -174.04 · zero fee -97.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 208/449 · 10s 196/449 · 20s 167/449 · 30s 122/449
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 280 runs, stalls over 5s 23/461927 loops, longest BTC price gap 21.8s · checks with no market quote 451/14525 (book fallback used 5767) · bad close samples 59 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 122/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 122/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 266/448 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 122 tickets at every delay (right 51/122): 5s -179.69 · 10s -184.89 · 20s -169.64 · 30s -163.64. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 86, of which right 59/86. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2718 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2706 | 66.8% | 65.4% | +0.014 | -0.003 to +0.032 | $+386.54 | NO EDGE |
| Lean (bet the side BTC is on now) | 2709 | 67.9% | 67.5% | +0.003 | -0.014 to +0.021 | $+91.24 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1398 | 45.6% | 39.0% | +0.067 | +0.043 to +0.090 | $+932.72 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 587 | 62.4% | 50.7% | +0.116 | +0.077 to +0.155 | $+682.74 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2106 -> **model is sharper**

## 3:30 left (2873 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2852 | 65.8% | 64.3% | +0.015 | -0.001 to +0.031 | $+428.36 | NO EDGE |
| Lean (bet the side BTC is on now) | 2858 | 72.6% | 71.6% | +0.010 | -0.006 to +0.025 | $+274.47 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1668 | 37.9% | 33.4% | +0.045 | +0.025 to +0.065 | $+752.37 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 323 | 61.3% | 51.2% | +0.101 | +0.049 to +0.152 | $+325.47 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1847 vs market 0.1886 -> **model is sharper**

## 3:00 left (2898 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2863 | 67.3% | 63.8% | +0.035 | +0.020 to +0.050 | $+994.58 | PASSES |
| Lean (bet the side BTC is on now) | 2867 | 75.9% | 75.2% | +0.007 | -0.008 to +0.022 | $+192.22 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1852 | 32.5% | 28.7% | +0.037 | +0.019 to +0.055 | $+688.64 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 123 | 87.0% | 72.1% | +0.149 | +0.088 to +0.209 | $+183.06 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1647 vs market 0.1675 -> **model is sharper**

## 2:00 left (2892 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2688 | 60.9% | 59.3% | +0.015 | +0.002 to +0.029 | $+408.68 | PASSES |
| Lean (bet the side BTC is on now) | 2638 | 82.0% | 80.1% | +0.018 | +0.004 to +0.032 | $+476.55 | PASSES |
| Edge (model beats the ask by 3c+) | 2191 | 20.7% | 19.7% | +0.011 | -0.003 to +0.024 | $+230.64 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 79 | 88.6% | 72.6% | +0.160 | +0.089 to +0.231 | $+126.63 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1286 vs market 0.1273 -> **market is sharper**

## 1:00 left (2851 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2097 | 49.6% | 46.3% | +0.033 | +0.020 to +0.046 | $+691.98 | PASSES |
| Lean (bet the side BTC is on now) | 1728 | 86.3% | 81.6% | +0.047 | +0.032 to +0.063 | $+817.95 | PASSES |
| Edge (model beats the ask by 3c+) | 2529 | 14.4% | 11.7% | +0.027 | +0.017 to +0.036 | $+670.43 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0831 vs market 0.0882 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3006, bias $-0.01, sd $0.30 (set BASIS_SD near 0)
- spot at open: n=3005, bias $-4.87, sd $38.85 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3474 | 1764 | 55% | 57% |
| 60%-70% | 3121 | 1888 | 65% | 71% |
| 70%-80% | 2577 | 1709 | 75% | 82% |
| 80%-90% | 5049 | 2243 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2963 | 14052 | 0.1554 | 0.1586 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3011 (2963 with decision logging, v16+)
- Markets with a signal: 1006
- Alerts attempted: 456 · delivered: 449 · delivery failed: 7
- Simulated fills (quote available, size not verified): 122
- Expired alerts: 327 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 399 markets, would have won 267, +303.88 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 203 markets, would have won 160, +540.81 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 19 markets, would have won 13, +14.66 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 410/449 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3074 · valid comparisons: 2860
- Missing/untrusted: 59 sampling gaps (>6s hole or <20 samples), 147 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.37, typical gap $8.77, worst $359.05
- Coinbase would have named the wrong winner: 83/2860 (2.9%)
- Rounds settling within $10 of the target: 311, wrong winner 77 (25%)
- Rounds settling within $25 of the target: 772, wrong winner 83 (11%)
- Rounds settling within $50 of the target: 1356, wrong winner 83 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 448 (goal: 300)
- Simulated paper trades: 122 · no-trade (expired/unconfirmed): 326
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 51/122 = 42% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -163.64 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 456
- Coinbase trade -> we received it: median 994 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1579 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 208/448 | 240 | 0 | +157.10 |
| 10s | 196/448 | 252 | 0 | +125.36 |
| 20s | 167/448 | 281 | 0 | +0.52 |
| 30s | 122/448 | 326 | 0 | -163.64 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 280 · loops: 461927 · loops over 5s: 23 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

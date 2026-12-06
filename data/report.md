# polybot report

Updated 2026-12-06 06:02 UTC | 14431 checkpoints logged | 13877 graded | 2936 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2888 settled rounds observed · 450 alerts (443 delivered) · **121 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 83/2788 valid rounds (3.0%) where Coinbase points at the wrong winner · missing 210
2. **Model vs market accuracy (Brier, lower is better):** model 0.1552 vs market 0.1582 on 2888 rounds -> model sharper
3. **Simulated profit after fees:** -184.24 on 121 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.55 to +0.51
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 121 trades at the live 0.11 coefficient -194.54 · zero fee -119.08. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 207/443 · 10s 195/443 · 20s 166/443 · 30s 121/443
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 273 runs, stalls over 5s 23/450377 loops, longest BTC price gap 21.8s · checks with no market quote 439/14159 (book fallback used 5647) · bad close samples 58 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 121/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 121/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 264/442 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 121 tickets at every delay (right 50/121): 5s -195.42 · 10s -200.62 · 20s -190.24 · 30s -184.24. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 86, of which right 59/86. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2648 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2636 | 67.0% | 65.3% | +0.017 | -0.000 to +0.034 | $+448.72 | NO EDGE |
| Lean (bet the side BTC is on now) | 2639 | 68.1% | 67.5% | +0.006 | -0.011 to +0.023 | $+157.81 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1363 | 45.9% | 39.1% | +0.067 | +0.044 to +0.091 | $+917.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 576 | 62.7% | 50.8% | +0.119 | +0.080 to +0.158 | $+685.24 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2104 -> **model is sharper**

## 3:30 left (2803 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2782 | 65.8% | 64.3% | +0.015 | -0.001 to +0.031 | $+412.46 | NO EDGE |
| Lean (bet the side BTC is on now) | 2788 | 72.7% | 71.6% | +0.010 | -0.006 to +0.026 | $+291.39 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1627 | 37.9% | 33.5% | +0.044 | +0.023 to +0.064 | $+712.37 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 318 | 61.0% | 51.2% | +0.098 | +0.046 to +0.150 | $+311.39 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1878 -> **model is sharper**

## 3:00 left (2825 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2792 | 67.4% | 63.9% | +0.035 | +0.020 to +0.050 | $+971.33 | PASSES |
| Lean (bet the side BTC is on now) | 2795 | 76.0% | 75.2% | +0.008 | -0.008 to +0.023 | $+211.63 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1803 | 32.2% | 28.8% | +0.034 | +0.016 to +0.052 | $+607.42 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 123 | 87.0% | 72.1% | +0.149 | +0.088 to +0.209 | $+183.06 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1643 vs market 0.1667 -> **model is sharper**

## 2:00 left (2820 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2621 | 60.8% | 59.3% | +0.015 | +0.001 to +0.028 | $+384.23 | PASSES |
| Lean (bet the side BTC is on now) | 2572 | 81.9% | 80.2% | +0.017 | +0.003 to +0.031 | $+426.78 | PASSES |
| Edge (model beats the ask by 3c+) | 2134 | 20.6% | 19.6% | +0.010 | -0.004 to +0.024 | $+213.25 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 78 | 88.5% | 72.6% | +0.159 | +0.087 to +0.231 | $+124.02 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1288 vs market 0.1273 -> **market is sharper**

## 1:00 left (2781 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2043 | 49.4% | 46.2% | +0.032 | +0.019 to +0.045 | $+651.16 | PASSES |
| Lean (bet the side BTC is on now) | 1685 | 86.3% | 81.6% | +0.047 | +0.031 to +0.063 | $+792.83 | PASSES |
| Edge (model beats the ask by 3c+) | 2472 | 14.5% | 11.8% | +0.027 | +0.017 to +0.037 | $+674.76 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0834 vs market 0.0886 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2931, bias $-0.01, sd $0.30 (set BASIS_SD near 0)
- spot at open: n=2930, bias $-4.99, sd $39.15 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3371 | 1716 | 55% | 57% |
| 60%-70% | 3054 | 1848 | 65% | 71% |
| 70%-80% | 2511 | 1666 | 75% | 81% |
| 80%-90% | 4930 | 2189 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2888 | 13697 | 0.1552 | 0.1582 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2936 (2888 with decision logging, v16+)
- Markets with a signal: 990
- Alerts attempted: 450 · delivered: 443 · delivery failed: 7
- Simulated fills (quote available, size not verified): 121
- Expired alerts: 322 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 392 markets, would have won 263, +301.02 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 199 markets, would have won 156, +518.92 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 19 markets, would have won 13, +14.66 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 405/443 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2998 · valid comparisons: 2788
- Missing/untrusted: 58 sampling gaps (>6s hole or <20 samples), 144 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.45, typical gap $8.85, worst $359.05
- Coinbase would have named the wrong winner: 83/2788 (3.0%)
- Rounds settling within $10 of the target: 305, wrong winner 77 (25%)
- Rounds settling within $25 of the target: 757, wrong winner 83 (11%)
- Rounds settling within $50 of the target: 1327, wrong winner 83 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 442 (goal: 300)
- Simulated paper trades: 121 · no-trade (expired/unconfirmed): 321
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 50/121 = 41% vs break-even 45.5% (price paid + fee)
- Paper P&L after fees: -184.24 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 450
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1577 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 207/442 | 235 | 0 | +141.37 |
| 10s | 195/442 | 247 | 0 | +109.63 |
| 20s | 166/442 | 276 | 0 | -20.08 |
| 30s | 121/442 | 321 | 0 | -184.24 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 273 · loops: 450377 · loops over 5s: 23 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

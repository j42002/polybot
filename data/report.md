# polybot report

Updated 2026-12-06 01:18 UTC | 14169 checkpoints logged | 13645 graded | 2887 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2839 settled rounds observed · 443 alerts (436 delivered) · **120 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 83/2742 valid rounds (3.0%) where Coinbase points at the wrong winner · missing 201
2. **Model vs market accuracy (Brier, lower is better):** model 0.1560 vs market 0.1591 on 2839 rounds -> model sharper
3. **Simulated profit after fees:** -188.85 on 120 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.62 to +0.47
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 120 trades at the live 0.11 coefficient -199.10 · zero fee -124.01. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 204/436 · 10s 192/436 · 20s 165/436 · 30s 120/436
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 268 runs, stalls over 5s 21/442130 loops, longest BTC price gap 21.8s · checks with no market quote 430/13897 (book fallback used 5554) · bad close samples 57 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 120/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 120/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 260/436 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 120 tickets at every delay (right 49/120): 5s -200.47 · 10s -205.67 · 20s -195.29 · 30s -188.85. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 84, of which right 57/84. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2603 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2591 | 66.8% | 65.3% | +0.015 | -0.003 to +0.033 | $+389.57 | NO EDGE |
| Lean (bet the side BTC is on now) | 2594 | 67.9% | 67.5% | +0.004 | -0.013 to +0.022 | $+110.55 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1346 | 46.0% | 39.2% | +0.068 | +0.044 to +0.092 | $+916.24 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 570 | 62.5% | 50.8% | +0.116 | +0.077 to +0.156 | $+663.50 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2045 vs market 0.2111 -> **model is sharper**

## 3:30 left (2756 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2735 | 65.7% | 64.3% | +0.014 | -0.002 to +0.030 | $+381.06 | NO EDGE |
| Lean (bet the side BTC is on now) | 2741 | 72.3% | 71.6% | +0.007 | -0.009 to +0.024 | $+199.75 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1607 | 37.9% | 33.4% | +0.045 | +0.024 to +0.065 | $+715.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 311 | 60.8% | 51.2% | +0.096 | +0.043 to +0.149 | $+298.37 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1853 vs market 0.1888 -> **model is sharper**

## 3:00 left (2778 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2745 | 67.2% | 63.9% | +0.033 | +0.018 to +0.049 | $+915.24 | PASSES |
| Lean (bet the side BTC is on now) | 2748 | 75.8% | 75.2% | +0.006 | -0.009 to +0.022 | $+175.66 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1779 | 32.3% | 28.8% | +0.034 | +0.016 to +0.053 | $+610.82 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 122 | 86.9% | 72.1% | +0.148 | +0.087 to +0.209 | $+180.16 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1653 vs market 0.1677 -> **model is sharper**

## 2:00 left (2773 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2577 | 61.0% | 59.4% | +0.015 | +0.001 to +0.029 | $+395.67 | PASSES |
| Lean (bet the side BTC is on now) | 2529 | 81.7% | 80.2% | +0.014 | +0.000 to +0.029 | $+364.69 | PASSES |
| Edge (model beats the ask by 3c+) | 2096 | 20.8% | 19.7% | +0.011 | -0.003 to +0.025 | $+237.97 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 77 | 88.3% | 72.4% | +0.159 | +0.086 to +0.232 | $+122.27 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1296 vs market 0.1283 -> **market is sharper**

## 1:00 left (2735 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2010 | 49.5% | 46.3% | +0.032 | +0.019 to +0.046 | $+646.80 | PASSES |
| Lean (bet the side BTC is on now) | 1658 | 86.2% | 81.5% | +0.047 | +0.031 to +0.063 | $+777.63 | PASSES |
| Edge (model beats the ask by 3c+) | 2431 | 14.6% | 11.8% | +0.028 | +0.018 to +0.038 | $+687.94 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0839 vs market 0.0894 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2882, bias $-0.01, sd $0.31 (set BASIS_SD near 0)
- spot at open: n=2881, bias $-5.03, sd $39.31 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3313 | 1688 | 55% | 57% |
| 60%-70% | 3007 | 1817 | 65% | 71% |
| 70%-80% | 2476 | 1642 | 75% | 81% |
| 80%-90% | 4838 | 2151 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2839 | 13465 | 0.156 | 0.1591 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2887 (2839 with decision logging, v16+)
- Markets with a signal: 975
- Alerts attempted: 443 · delivered: 436 · delivery failed: 7
- Simulated fills (quote available, size not verified): 120
- Expired alerts: 316 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 386 markets, would have won 258, +284.13 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 197 markets, would have won 154, +510.04 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 398/436 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2943 · valid comparisons: 2742
- Missing/untrusted: 57 sampling gaps (>6s hole or <20 samples), 136 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.51, typical gap $8.91, worst $359.05
- Coinbase would have named the wrong winner: 83/2742 (3.0%)
- Rounds settling within $10 of the target: 303, wrong winner 77 (25%)
- Rounds settling within $25 of the target: 750, wrong winner 83 (11%)
- Rounds settling within $50 of the target: 1312, wrong winner 83 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 436 (goal: 300)
- Simulated paper trades: 120 · no-trade (expired/unconfirmed): 316
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 49/120 = 41% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -188.85 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 443
- Coinbase trade -> we received it: median 990 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1577 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 204/436 | 232 | 0 | +107.45 |
| 10s | 192/436 | 244 | 0 | +75.71 |
| 20s | 165/436 | 271 | 0 | -25.13 |
| 30s | 120/436 | 316 | 0 | -188.85 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 268 · loops: 442130 · loops over 5s: 21 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

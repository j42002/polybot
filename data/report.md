# polybot report

Updated 2026-12-06 15:31 UTC | 14953 checkpoints logged | 14387 graded | 3043 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2995 settled rounds observed · 462 alerts (455 delivered) · **122 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 83/2890 valid rounds (2.9%) where Coinbase points at the wrong winner · missing 217
2. **Model vs market accuracy (Brier, lower is better):** model 0.1556 vs market 0.1590 on 2995 rounds -> model sharper
3. **Simulated profit after fees:** -163.64 on 122 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.39 to +0.70
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 122 trades at the live 0.11 coefficient -174.04 · zero fee -97.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 209/455 · 10s 196/455 · 20s 167/455 · 30s 122/455
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 283 runs, stalls over 5s 23/466877 loops, longest BTC price gap 21.8s · checks with no market quote 452/14681 (book fallback used 5834) · bad close samples 59 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 122/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 122/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 270/454 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 122 tickets at every delay (right 51/122): 5s -179.69 · 10s -184.89 · 20s -169.64 · 30s -163.64. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 87, of which right 60/87. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2749 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2737 | 66.7% | 65.4% | +0.014 | -0.004 to +0.031 | $+369.79 | NO EDGE |
| Lean (bet the side BTC is on now) | 2740 | 67.8% | 67.5% | +0.003 | -0.014 to +0.020 | $+86.90 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1417 | 45.6% | 39.0% | +0.066 | +0.043 to +0.089 | $+934.62 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 595 | 62.4% | 50.8% | +0.116 | +0.077 to +0.155 | $+690.30 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2043 vs market 0.2107 -> **model is sharper**

## 3:30 left (2905 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2884 | 65.7% | 64.3% | +0.014 | -0.002 to +0.030 | $+401.90 | NO EDGE |
| Lean (bet the side BTC is on now) | 2890 | 72.5% | 71.6% | +0.009 | -0.007 to +0.025 | $+257.93 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1687 | 37.9% | 33.5% | +0.045 | +0.024 to +0.065 | $+753.87 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 326 | 61.7% | 51.3% | +0.104 | +0.052 to +0.155 | $+338.18 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1848 vs market 0.1888 -> **model is sharper**

## 3:00 left (2929 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2894 | 67.2% | 63.8% | +0.034 | +0.019 to +0.048 | $+973.02 | PASSES |
| Lean (bet the side BTC is on now) | 2898 | 75.8% | 75.2% | +0.006 | -0.009 to +0.020 | $+160.48 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1873 | 32.4% | 28.6% | +0.038 | +0.020 to +0.055 | $+704.20 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 123 | 87.0% | 72.1% | +0.149 | +0.088 to +0.209 | $+183.06 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1651 vs market 0.1680 -> **model is sharper**

## 2:00 left (2923 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2717 | 60.9% | 59.4% | +0.015 | +0.002 to +0.029 | $+419.53 | PASSES |
| Lean (bet the side BTC is on now) | 2667 | 82.0% | 80.1% | +0.018 | +0.005 to +0.032 | $+492.24 | PASSES |
| Edge (model beats the ask by 3c+) | 2216 | 20.8% | 19.7% | +0.012 | -0.002 to +0.026 | $+264.63 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 79 | 88.6% | 72.6% | +0.160 | +0.089 to +0.231 | $+126.63 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1288 vs market 0.1279 -> **market is sharper**

## 1:00 left (2881 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2120 | 49.6% | 46.3% | +0.033 | +0.020 to +0.046 | $+696.67 | PASSES |
| Lean (bet the side BTC is on now) | 1746 | 86.4% | 81.5% | +0.049 | +0.033 to +0.065 | $+855.71 | PASSES |
| Edge (model beats the ask by 3c+) | 2555 | 14.6% | 11.8% | +0.028 | +0.018 to +0.038 | $+714.83 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0831 vs market 0.0888 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3038, bias $-0.01, sd $0.30 (set BASIS_SD near 0)
- spot at open: n=3037, bias $-4.99, sd $38.82 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3511 | 1782 | 55% | 57% |
| 60%-70% | 3169 | 1912 | 65% | 71% |
| 70%-80% | 2603 | 1727 | 75% | 82% |
| 80%-90% | 5093 | 2265 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2995 | 14207 | 0.1556 | 0.159 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3043 (2995 with decision logging, v16+)
- Markets with a signal: 1017
- Alerts attempted: 462 · delivered: 455 · delivery failed: 7
- Simulated fills (quote available, size not verified): 122
- Expired alerts: 333 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 403 markets, would have won 270, +312.27 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 204 markets, would have won 161, +545.28 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 19 markets, would have won 13, +14.66 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 416/455 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3107 · valid comparisons: 2890
- Missing/untrusted: 59 sampling gaps (>6s hole or <20 samples), 150 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.35, typical gap $8.73, worst $359.05
- Coinbase would have named the wrong winner: 83/2890 (2.9%)
- Rounds settling within $10 of the target: 315, wrong winner 77 (24%)
- Rounds settling within $25 of the target: 781, wrong winner 83 (11%)
- Rounds settling within $50 of the target: 1366, wrong winner 83 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 454 (goal: 300)
- Simulated paper trades: 122 · no-trade (expired/unconfirmed): 332
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 51/122 = 42% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -163.64 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 462
- Coinbase trade -> we received it: median 994 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1577 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 209/454 | 245 | 0 | +162.15 |
| 10s | 196/454 | 258 | 0 | +125.36 |
| 20s | 167/454 | 287 | 0 | +0.52 |
| 30s | 122/454 | 332 | 0 | -163.64 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 283 · loops: 466877 · loops over 5s: 23 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

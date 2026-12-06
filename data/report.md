# polybot report

Updated 2026-12-06 11:44 UTC | 14744 checkpoints logged | 14183 graded | 3000 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2952 settled rounds observed · 455 alerts (448 delivered) · **122 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 83/2850 valid rounds (2.9%) where Coinbase points at the wrong winner · missing 213
2. **Model vs market accuracy (Brier, lower is better):** model 0.1553 vs market 0.1585 on 2952 rounds -> model sharper
3. **Simulated profit after fees:** -163.64 on 122 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.39 to +0.70
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 122 trades at the live 0.11 coefficient -174.04 · zero fee -97.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 208/448 · 10s 196/448 · 20s 167/448 · 30s 122/448
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 279 runs, stalls over 5s 23/460277 loops, longest BTC price gap 21.8s · checks with no market quote 449/14472 (book fallback used 5749) · bad close samples 58 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 122/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 122/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 266/447 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 122 tickets at every delay (right 51/122): 5s -179.69 · 10s -184.89 · 20s -169.64 · 30s -163.64. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 86, of which right 59/86. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2709 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2697 | 66.9% | 65.4% | +0.015 | -0.002 to +0.032 | $+403.16 | NO EDGE |
| Lean (bet the side BTC is on now) | 2700 | 67.9% | 67.5% | +0.004 | -0.013 to +0.021 | $+107.86 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1394 | 45.8% | 39.0% | +0.068 | +0.044 to +0.091 | $+943.88 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 586 | 62.5% | 50.7% | +0.117 | +0.079 to +0.156 | $+687.98 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2107 -> **model is sharper**

## 3:30 left (2864 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2843 | 65.8% | 64.3% | +0.016 | -0.000 to +0.031 | $+442.36 | NO EDGE |
| Lean (bet the side BTC is on now) | 2849 | 72.7% | 71.6% | +0.010 | -0.005 to +0.026 | $+297.36 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1660 | 38.0% | 33.4% | +0.045 | +0.025 to +0.066 | $+753.10 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 322 | 61.5% | 51.2% | +0.103 | +0.052 to +0.155 | $+332.57 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1846 vs market 0.1885 -> **model is sharper**

## 3:00 left (2887 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2853 | 67.2% | 63.8% | +0.034 | +0.019 to +0.049 | $+968.70 | PASSES |
| Lean (bet the side BTC is on now) | 2857 | 75.9% | 75.2% | +0.007 | -0.008 to +0.022 | $+195.51 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1843 | 32.3% | 28.7% | +0.036 | +0.018 to +0.054 | $+662.67 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 123 | 87.0% | 72.1% | +0.149 | +0.088 to +0.209 | $+183.06 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1646 vs market 0.1672 -> **model is sharper**

## 2:00 left (2882 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2678 | 60.8% | 59.3% | +0.015 | +0.001 to +0.028 | $+397.24 | PASSES |
| Lean (bet the side BTC is on now) | 2628 | 82.0% | 80.2% | +0.018 | +0.004 to +0.032 | $+473.70 | PASSES |
| Edge (model beats the ask by 3c+) | 2185 | 20.7% | 19.7% | +0.011 | -0.003 to +0.024 | $+231.04 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 79 | 88.6% | 72.6% | +0.160 | +0.089 to +0.231 | $+126.63 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1287 vs market 0.1273 -> **market is sharper**

## 1:00 left (2841 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2092 | 49.5% | 46.3% | +0.032 | +0.019 to +0.045 | $+678.40 | PASSES |
| Lean (bet the side BTC is on now) | 1723 | 86.4% | 81.6% | +0.047 | +0.031 to +0.063 | $+814.87 | PASSES |
| Edge (model beats the ask by 3c+) | 2520 | 14.4% | 11.7% | +0.026 | +0.017 to +0.036 | $+667.08 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0831 vs market 0.0881 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2995, bias $-0.01, sd $0.30 (set BASIS_SD near 0)
- spot at open: n=2994, bias $-4.91, sd $38.87 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3459 | 1757 | 55% | 57% |
| 60%-70% | 3113 | 1884 | 65% | 71% |
| 70%-80% | 2568 | 1702 | 75% | 82% |
| 80%-90% | 5032 | 2235 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2952 | 14003 | 0.1553 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3000 (2952 with decision logging, v16+)
- Markets with a signal: 1004
- Alerts attempted: 455 · delivered: 448 · delivery failed: 7
- Simulated fills (quote available, size not verified): 122
- Expired alerts: 326 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 398 markets, would have won 267, +310.98 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 203 markets, would have won 160, +540.81 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 19 markets, would have won 13, +14.66 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 409/448 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3063 · valid comparisons: 2850
- Missing/untrusted: 58 sampling gaps (>6s hole or <20 samples), 147 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.37, typical gap $8.78, worst $359.05
- Coinbase would have named the wrong winner: 83/2850 (2.9%)
- Rounds settling within $10 of the target: 310, wrong winner 77 (25%)
- Rounds settling within $25 of the target: 770, wrong winner 83 (11%)
- Rounds settling within $50 of the target: 1354, wrong winner 83 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 447 (goal: 300)
- Simulated paper trades: 122 · no-trade (expired/unconfirmed): 325
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 51/122 = 42% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -163.64 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 455
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1577 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 208/447 | 239 | 0 | +157.10 |
| 10s | 196/447 | 251 | 0 | +125.36 |
| 20s | 167/447 | 280 | 0 | +0.52 |
| 30s | 122/447 | 325 | 0 | -163.64 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 279 · loops: 460277 · loops over 5s: 23 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

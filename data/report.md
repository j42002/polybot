# polybot report

Updated 2026-12-25 17:50 UTC | 39484 checkpoints logged | 36085 graded | 8026 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7978 settled rounds observed · 1095 alerts (1070 delivered) · **273 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 156/7615 valid rounds (2.0%) where Coinbase points at the wrong winner · missing 791
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1574 on 7978 rounds -> model sharper
3. **Simulated profit after fees:** -279.79 on 273 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.43 to +0.38
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 273 trades at the live 0.11 coefficient -302.99 · zero fee -133.05. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 535/1070 · 10s 467/1070 · 20s 372/1070 · 30s 273/1070
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 765 runs, stalls over 5s 80/1262025 loops, longest BTC price gap 1162.7s · checks with no market quote 3286/39212 (book fallback used 13680) · bad close samples 174 · undelivered alerts 25 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 273/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 273/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 660/1069 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 273 tickets at every delay (right 115/273): 5s -368.31 · 10s -374.69 · 20s -367.74 · 30s -279.79. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 262, of which right 179/262. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6605 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6559 | 66.0% | 65.3% | +0.007 | -0.004 to +0.018 | $+479.31 | NO EDGE |
| Lean (bet the side BTC is on now) | 6568 | 68.0% | 67.5% | +0.005 | -0.006 to +0.016 | $+304.22 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3249 | 45.3% | 38.6% | +0.067 | +0.052 to +0.082 | $+2174.37 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1297 | 64.1% | 50.8% | +0.134 | +0.108 to +0.159 | $+1733.84 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2034 vs market 0.2096 -> **model is sharper**

## 3:30 left (7001 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6940 | 66.0% | 64.3% | +0.017 | +0.007 to +0.027 | $+1157.46 | PASSES |
| Lean (bet the side BTC is on now) | 6953 | 72.6% | 71.8% | +0.008 | -0.002 to +0.019 | $+582.27 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3965 | 38.2% | 33.2% | +0.050 | +0.037 to +0.063 | $+1990.75 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 777 | 63.2% | 50.9% | +0.123 | +0.090 to +0.156 | $+956.96 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1838 vs market 0.1883 -> **model is sharper**

## 3:00 left (7163 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7070 | 66.1% | 63.5% | +0.026 | +0.017 to +0.036 | $+1845.95 | PASSES |
| Lean (bet the side BTC is on now) | 7086 | 75.7% | 75.1% | +0.007 | -0.003 to +0.016 | $+478.62 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4421 | 32.3% | 28.3% | +0.040 | +0.028 to +0.051 | $+1753.01 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 255 | 85.5% | 72.2% | +0.133 | +0.089 to +0.177 | $+339.17 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1683 -> **model is sharper**

## 2:00 left (7697 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7219 | 62.0% | 59.4% | +0.026 | +0.017 to +0.034 | $+1844.36 | PASSES |
| Lean (bet the side BTC is on now) | 7118 | 82.1% | 79.8% | +0.023 | +0.015 to +0.031 | $+1638.45 | PASSES |
| Edge (model beats the ask by 3c+) | 5736 | 22.1% | 19.9% | +0.022 | +0.013 to +0.030 | $+1239.04 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 216 | 90.7% | 72.4% | +0.184 | +0.145 to +0.223 | $+397.17 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1288 vs market 0.1295 -> **model is sharper**

## 1:00 left (7619 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5744 | 50.0% | 47.0% | +0.030 | +0.022 to +0.038 | $+1744.10 | PASSES |
| Lean (bet the side BTC is on now) | 4801 | 86.8% | 81.8% | +0.050 | +0.041 to +0.060 | $+2416.59 | PASSES |
| Edge (model beats the ask by 3c+) | 6699 | 14.8% | 11.9% | +0.029 | +0.023 to +0.035 | $+1927.39 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0827 vs market 0.0890 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7992, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=7990, bias $-1.49, sd $33.39 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8823 | 4517 | 55% | 57% |
| 60%-70% | 8008 | 4901 | 65% | 71% |
| 70%-80% | 6380 | 4362 | 75% | 83% |
| 80%-90% | 12863 | 5942 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7978 | 35905 | 0.1535 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8026 (7978 with decision logging, v16+)
- Markets with a signal: 2333
- Alerts attempted: 1095 · delivered: 1070 · delivery failed: 25
- Simulated fills (quote available, size not verified): 273
- Expired alerts: 797 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 930 markets, would have won 642, +900.90 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 408 markets, would have won 327, +1113.87 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 7 markets, would have won 3, -5.16 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 52 markets, would have won 42, +88.74 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1015/1070 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8406 · valid comparisons: 7615
- Missing/untrusted: 174 sampling gaps (>6s hole or <20 samples), 579 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.81, typical gap $15.50, worst $559.71
- Coinbase would have named the wrong winner: 156/7615 (2.0%)
- Rounds settling within $10 of the target: 900, wrong winner 145 (16%)
- Rounds settling within $25 of the target: 2238, wrong winner 152 (7%)
- Rounds settling within $50 of the target: 3916, wrong winner 152 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1069 (goal: 300)
- Simulated paper trades: 273 · no-trade (expired/unconfirmed): 796
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 115/273 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -279.79 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1095
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 535/1069 | 534 | 0 | +642.09 |
| 10s | 467/1069 | 602 | 0 | +473.58 |
| 20s | 372/1069 | 697 | 0 | +29.13 |
| 30s | 273/1069 | 796 | 0 | -279.79 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 765 · loops: 1262025 · loops over 5s: 80 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

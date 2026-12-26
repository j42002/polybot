# polybot report

Updated 2026-12-26 05:15 UTC | 40109 checkpoints logged | 36629 graded | 8153 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8105 settled rounds observed · 1108 alerts (1081 delivered) · **273 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 159/7736 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 802
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1574 on 8105 rounds -> model sharper
3. **Simulated profit after fees:** -279.79 on 273 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.43 to +0.38
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 273 trades at the live 0.11 coefficient -302.99 · zero fee -133.05. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 540/1081 · 10s 471/1081 · 20s 374/1081 · 30s 273/1081
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 777 runs, stalls over 5s 83/1281816 loops, longest BTC price gap 1162.7s · checks with no market quote 3366/39837 (book fallback used 13898) · bad close samples 176 · undelivered alerts 27 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 273/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 273/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 667/1080 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 273 tickets at every delay (right 115/273): 5s -368.31 · 10s -374.69 · 20s -367.74 · 30s -279.79. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 267, of which right 182/267. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6705 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6659 | 66.1% | 65.3% | +0.008 | -0.003 to +0.019 | $+507.34 | NO EDGE |
| Lean (bet the side BTC is on now) | 6668 | 68.0% | 67.5% | +0.005 | -0.006 to +0.016 | $+309.57 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3294 | 45.2% | 38.6% | +0.066 | +0.051 to +0.081 | $+2176.81 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1309 | 64.0% | 50.8% | +0.133 | +0.107 to +0.158 | $+1736.32 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2035 vs market 0.2097 -> **model is sharper**

## 3:30 left (7105 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7044 | 66.0% | 64.3% | +0.017 | +0.007 to +0.027 | $+1213.47 | PASSES |
| Lean (bet the side BTC is on now) | 7057 | 72.7% | 71.8% | +0.009 | -0.001 to +0.019 | $+614.28 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4017 | 38.3% | 33.2% | +0.051 | +0.038 to +0.064 | $+2039.65 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 791 | 63.2% | 50.8% | +0.124 | +0.091 to +0.157 | $+979.39 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1837 vs market 0.1884 -> **model is sharper**

## 3:00 left (7271 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7178 | 66.2% | 63.6% | +0.027 | +0.017 to +0.036 | $+1907.68 | PASSES |
| Lean (bet the side BTC is on now) | 7194 | 75.8% | 75.0% | +0.008 | -0.002 to +0.017 | $+541.04 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4484 | 32.2% | 28.3% | +0.039 | +0.027 to +0.050 | $+1735.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 259 | 85.7% | 72.2% | +0.135 | +0.092 to +0.178 | $+350.57 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1682 -> **model is sharper**

## 2:00 left (7808 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7326 | 62.1% | 59.5% | +0.026 | +0.018 to +0.034 | $+1905.24 | PASSES |
| Lean (bet the side BTC is on now) | 7223 | 82.1% | 79.8% | +0.022 | +0.014 to +0.031 | $+1614.63 | PASSES |
| Edge (model beats the ask by 3c+) | 5818 | 22.2% | 20.0% | +0.022 | +0.013 to +0.031 | $+1282.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 223 | 91.0% | 72.3% | +0.188 | +0.150 to +0.226 | $+418.64 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1295 -> **model is sharper**

## 1:00 left (7740 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5840 | 50.0% | 47.0% | +0.030 | +0.022 to +0.038 | $+1764.03 | PASSES |
| Lean (bet the side BTC is on now) | 4882 | 86.8% | 81.8% | +0.050 | +0.041 to +0.060 | $+2460.34 | PASSES |
| Edge (model beats the ask by 3c+) | 6807 | 14.7% | 11.9% | +0.028 | +0.022 to +0.034 | $+1916.44 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0827 vs market 0.0887 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8119, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=8117, bias $-1.50, sd $33.21 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8967 | 4588 | 55% | 57% |
| 60%-70% | 8142 | 4979 | 65% | 71% |
| 70%-80% | 6476 | 4431 | 75% | 83% |
| 80%-90% | 13033 | 6027 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8105 | 36449 | 0.1535 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8153 (8105 with decision logging, v16+)
- Markets with a signal: 2367
- Alerts attempted: 1108 · delivered: 1081 · delivery failed: 27
- Simulated fills (quote available, size not verified): 273
- Expired alerts: 808 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 943 markets, would have won 651, +913.48 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 418 markets, would have won 336, +1147.27 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 7 markets, would have won 3, -5.16 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 53 markets, would have won 43, +92.32 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1026/1081 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8538 · valid comparisons: 7736
- Missing/untrusted: 176 sampling gaps (>6s hole or <20 samples), 588 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.78, typical gap $15.38, worst $559.71
- Coinbase would have named the wrong winner: 159/7736 (2.1%)
- Rounds settling within $10 of the target: 922, wrong winner 148 (16%)
- Rounds settling within $25 of the target: 2284, wrong winner 155 (7%)
- Rounds settling within $50 of the target: 3989, wrong winner 155 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1080 (goal: 300)
- Simulated paper trades: 273 · no-trade (expired/unconfirmed): 807
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 115/273 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -279.79 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1108
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1619 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 540/1080 | 540 | 0 | +655.64 |
| 10s | 471/1080 | 609 | 0 | +480.84 |
| 20s | 374/1080 | 706 | 0 | +36.63 |
| 30s | 273/1080 | 807 | 0 | -279.79 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 777 · loops: 1281816 · loops over 5s: 83 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

# polybot report

Updated 2026-12-22 03:14 UTC | 34846 checkpoints logged | 32032 graded | 7084 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7036 settled rounds observed · 944 alerts (925 delivered) · **242 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 146/6717 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 688
2. **Model vs market accuracy (Brier, lower is better):** model 0.1540 vs market 0.1577 on 7036 rounds -> model sharper
3. **Simulated profit after fees:** -270.10 on 242 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.61 to +0.38
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 242 trades at the live 0.11 coefficient -290.85 · zero fee -138.76. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 458/925 · 10s 403/925 · 20s 338/925 · 30s 242/925
5. **Max drawdown:** -330.94
6. **Loop health and missing data:** 674 runs, stalls over 5s 65/1111916 loops, longest BTC price gap 1162.7s · checks with no market quote 2696/34574 (book fallback used 11954) · bad close samples 154 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 242/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 242/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 566/924 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 242 tickets at every delay (right 101/242): 5s -366.30 · 10s -371.92 · 20s -358.05 · 30s -270.10. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 216, of which right 145/216. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5902 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5856 | 65.9% | 65.4% | +0.005 | -0.007 to +0.017 | $+298.21 | NO EDGE |
| Lean (bet the side BTC is on now) | 5865 | 67.9% | 67.6% | +0.003 | -0.009 to +0.015 | $+171.45 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2907 | 44.8% | 38.3% | +0.065 | +0.049 to +0.081 | $+1886.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1136 | 63.5% | 50.6% | +0.129 | +0.101 to +0.156 | $+1460.38 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2095 -> **model is sharper**

## 3:30 left (6246 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6186 | 65.8% | 64.4% | +0.014 | +0.003 to +0.025 | $+854.93 | PASSES |
| Lean (bet the side BTC is on now) | 6199 | 72.6% | 71.9% | +0.008 | -0.003 to +0.019 | $+483.70 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3540 | 37.6% | 32.9% | +0.047 | +0.033 to +0.061 | $+1670.91 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 684 | 63.0% | 51.0% | +0.120 | +0.085 to +0.155 | $+822.92 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1884 -> **model is sharper**

## 3:00 left (6366 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6278 | 66.0% | 63.6% | +0.024 | +0.014 to +0.034 | $+1516.54 | PASSES |
| Lean (bet the side BTC is on now) | 6293 | 75.8% | 75.2% | +0.006 | -0.004 to +0.016 | $+367.30 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3980 | 31.9% | 28.1% | +0.037 | +0.025 to +0.049 | $+1477.71 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 227 | 84.1% | 72.3% | +0.119 | +0.071 to +0.167 | $+269.46 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1683 -> **model is sharper**

## 2:00 left (6796 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6358 | 62.1% | 59.5% | +0.026 | +0.017 to +0.035 | $+1646.07 | PASSES |
| Lean (bet the side BTC is on now) | 6273 | 82.2% | 80.0% | +0.023 | +0.014 to +0.032 | $+1419.93 | PASSES |
| Edge (model beats the ask by 3c+) | 5079 | 21.9% | 19.9% | +0.020 | +0.011 to +0.029 | $+1020.94 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 198 | 90.9% | 72.5% | +0.184 | +0.144 to +0.225 | $+365.26 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1290 vs market 0.1293 -> **model is sharper**

## 1:00 left (6722 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5047 | 49.7% | 46.6% | +0.031 | +0.023 to +0.040 | $+1587.17 | PASSES |
| Lean (bet the side BTC is on now) | 4213 | 86.6% | 81.6% | +0.050 | +0.040 to +0.060 | $+2113.83 | PASSES |
| Edge (model beats the ask by 3c+) | 5910 | 15.0% | 11.9% | +0.031 | +0.024 to +0.037 | $+1823.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0827 vs market 0.0899 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7050, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=7048, bias $-1.45, sd $34.84 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7807 | 3997 | 55% | 57% |
| 60%-70% | 7137 | 4350 | 65% | 70% |
| 70%-80% | 5694 | 3886 | 75% | 83% |
| 80%-90% | 11383 | 5246 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7036 | 31852 | 0.154 | 0.1577 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7084 (7036 with decision logging, v16+)
- Markets with a signal: 2054
- Alerts attempted: 944 · delivered: 925 · delivery failed: 19
- Simulated fills (quote available, size not verified): 242
- Expired alerts: 683 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 833 markets, would have won 572, +779.22 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 373 markets, would have won 298, +999.80 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 5 markets, would have won 1, -14.63 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 41 markets, would have won 31, +51.61 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 873/925 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7405 · valid comparisons: 6717
- Missing/untrusted: 154 sampling gaps (>6s hole or <20 samples), 496 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.80, typical gap $16.47, worst $559.71
- Coinbase would have named the wrong winner: 146/6717 (2.2%)
- Rounds settling within $10 of the target: 797, wrong winner 135 (17%)
- Rounds settling within $25 of the target: 1956, wrong winner 142 (7%)
- Rounds settling within $50 of the target: 3419, wrong winner 142 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 924 (goal: 300)
- Simulated paper trades: 242 · no-trade (expired/unconfirmed): 682
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 101/242 = 42% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -270.10 at $10 a trade · max drawdown: -330.94

## Ticket speed (measured, not assumed)

- Tickets: 944
- Coinbase trade -> we received it: median 998 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 458/924 | 466 | 0 | +440.73 |
| 10s | 403/924 | 521 | 0 | +345.13 |
| 20s | 338/924 | 586 | 0 | +70.33 |
| 30s | 242/924 | 682 | 0 | -270.10 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 674 · loops: 1111916 · loops over 5s: 65 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

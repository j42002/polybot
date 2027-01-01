# polybot report

Updated 2027-01-01 20:02 UTC | 48670 checkpoints logged | 42701 graded | 9880 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9832 settled rounds observed · 1278 alerts (1241 delivered) · **327 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 197/9393 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 968
2. **Model vs market accuracy (Brier, lower is better):** model 0.1533 vs market 0.1566 on 9832 rounds -> model sharper
3. **Simulated profit after fees:** -324.28 on 327 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.28 to +0.29
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 327 trades at the live 0.11 coefficient -352.07 · zero fee -148.47. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 652/1241 · 10s 570/1241 · 20s 434/1241 · 30s 327/1241
5. **Max drawdown:** -447.03
6. **Loop health and missing data:** 943 runs, stalls over 5s 99/1555660 loops, longest BTC price gap 1162.7s · checks with no market quote 5855/48398 (book fallback used 15246) · bad close samples 203 · undelivered alerts 37 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 327/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 327/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 756/1240 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 327 tickets at every delay (right 138/327): 5s -411.93 · 10s -421.77 · 20s -410.10 · 30s -324.28. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 325, of which right 218/325. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7538 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7490 | 65.9% | 65.3% | +0.006 | -0.004 to +0.017 | $+477.43 | NO EDGE |
| Lean (bet the side BTC is on now) | 7501 | 68.0% | 67.5% | +0.005 | -0.006 to +0.015 | $+345.52 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3693 | 45.1% | 38.6% | +0.064 | +0.050 to +0.079 | $+2371.95 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1476 | 63.8% | 50.8% | +0.131 | +0.107 to +0.155 | $+1928.16 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2094 -> **model is sharper**

## 3:30 left (8070 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8005 | 65.8% | 64.1% | +0.016 | +0.007 to +0.026 | $+1292.00 | PASSES |
| Lean (bet the side BTC is on now) | 8021 | 72.5% | 71.6% | +0.009 | -0.001 to +0.018 | $+715.53 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4542 | 38.2% | 33.4% | +0.048 | +0.036 to +0.061 | $+2191.16 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 920 | 62.6% | 50.9% | +0.117 | +0.087 to +0.148 | $+1077.36 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1887 -> **model is sharper**

## 3:00 left (8331 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8230 | 65.8% | 63.4% | +0.024 | +0.015 to +0.032 | $+1944.09 | PASSES |
| Lean (bet the side BTC is on now) | 8245 | 75.7% | 74.8% | +0.009 | -0.000 to +0.017 | $+707.85 | NO EDGE |
| Edge (model beats the ask by 3c+) | 5146 | 32.3% | 28.5% | +0.037 | +0.027 to +0.048 | $+1925.67 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 293 | 85.7% | 72.2% | +0.135 | +0.095 to +0.175 | $+395.24 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1663 vs market 0.1684 -> **model is sharper**

## 2:00 left (9362 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8788 | 61.7% | 59.2% | +0.025 | +0.017 to +0.032 | $+2155.98 | PASSES |
| Lean (bet the side BTC is on now) | 8663 | 81.6% | 79.5% | +0.020 | +0.013 to +0.028 | $+1750.96 | PASSES |
| Edge (model beats the ask by 3c+) | 7012 | 22.5% | 20.2% | +0.023 | +0.015 to +0.031 | $+1615.06 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 279 | 90.0% | 72.2% | +0.178 | +0.142 to +0.214 | $+496.58 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1308 vs market 0.1309 -> **model is sharper**

## 1:00 left (9400 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7120 | 50.4% | 47.3% | +0.031 | +0.024 to +0.038 | $+2187.64 | PASSES |
| Lean (bet the side BTC is on now) | 5974 | 86.5% | 81.4% | +0.051 | +0.043 to +0.059 | $+3045.46 | PASSES |
| Edge (model beats the ask by 3c+) | 8291 | 14.6% | 12.0% | +0.027 | +0.021 to +0.032 | $+2203.38 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0846 vs market 0.0896 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9846, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9844, bias $-1.47, sd $30.87 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 10381 | 5362 | 55% | 57% |
| 60%-70% | 9424 | 5791 | 65% | 71% |
| 70%-80% | 7597 | 5234 | 75% | 83% |
| 80%-90% | 15288 | 7205 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9832 | 42521 | 0.1533 | 0.1566 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9880 (9832 with decision logging, v16+)
- Markets with a signal: 2722
- Alerts attempted: 1278 · delivered: 1241 · delivery failed: 37
- Simulated fills (quote available, size not verified): 327
- Expired alerts: 914 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1087 markets, would have won 756, +1077.54 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 470 markets, would have won 376, +1263.72 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 10 markets, would have won 5, -3.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 61 markets, would have won 51, +119.29 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1183/1241 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 10361 · valid comparisons: 9393
- Missing/untrusted: 203 sampling gaps (>6s hole or <20 samples), 727 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.72, typical gap $14.08, worst $559.71
- Coinbase would have named the wrong winner: 197/9393 (2.1%)
- Rounds settling within $10 of the target: 1248, wrong winner 182 (15%)
- Rounds settling within $25 of the target: 2971, wrong winner 193 (6%)
- Rounds settling within $50 of the target: 5098, wrong winner 193 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1240 (goal: 300)
- Simulated paper trades: 327 · no-trade (expired/unconfirmed): 913
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 138/327 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -324.28 at $10 a trade · max drawdown: -447.03

## Ticket speed (measured, not assumed)

- Tickets: 1278
- Coinbase trade -> we received it: median 1011 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 67 ms (worst 614)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 652/1240 | 588 | 0 | +727.22 |
| 10s | 570/1240 | 670 | 0 | +532.71 |
| 20s | 434/1240 | 806 | 0 | +37.40 |
| 30s | 327/1240 | 913 | 0 | -324.28 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 943 · loops: 1555660 · loops over 5s: 99 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

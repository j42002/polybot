# polybot report

Updated 2027-01-01 18:07 UTC | 48566 checkpoints logged | 42620 graded | 9859 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9811 settled rounds observed · 1276 alerts (1239 delivered) · **327 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 197/9372 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 967
2. **Model vs market accuracy (Brier, lower is better):** model 0.1533 vs market 0.1566 on 9811 rounds -> model sharper
3. **Simulated profit after fees:** -324.28 on 327 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.28 to +0.29
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 327 trades at the live 0.11 coefficient -352.07 · zero fee -148.47. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 652/1239 · 10s 570/1239 · 20s 434/1239 · 30s 327/1239
5. **Max drawdown:** -447.03
6. **Loop health and missing data:** 941 runs, stalls over 5s 99/1552360 loops, longest BTC price gap 1162.7s · checks with no market quote 5835/48294 (book fallback used 15209) · bad close samples 203 · undelivered alerts 37 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 327/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 327/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 755/1238 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 327 tickets at every delay (right 138/327): 5s -411.93 · 10s -421.77 · 20s -410.10 · 30s -324.28. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 325, of which right 218/325. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7526 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7478 | 65.9% | 65.3% | +0.006 | -0.004 to +0.017 | $+462.17 | NO EDGE |
| Lean (bet the side BTC is on now) | 7489 | 68.0% | 67.5% | +0.005 | -0.006 to +0.015 | $+337.05 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3686 | 45.1% | 38.6% | +0.064 | +0.050 to +0.079 | $+2374.33 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1474 | 63.8% | 50.8% | +0.131 | +0.107 to +0.155 | $+1928.94 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2095 -> **model is sharper**

## 3:30 left (8057 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7992 | 65.7% | 64.1% | +0.016 | +0.006 to +0.025 | $+1273.37 | PASSES |
| Lean (bet the side BTC is on now) | 8008 | 72.5% | 71.6% | +0.009 | -0.001 to +0.018 | $+701.58 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4534 | 38.3% | 33.4% | +0.048 | +0.036 to +0.061 | $+2192.05 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 919 | 62.6% | 50.9% | +0.117 | +0.086 to +0.147 | $+1071.79 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1887 -> **model is sharper**

## 3:00 left (8316 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8215 | 65.9% | 63.5% | +0.024 | +0.015 to +0.033 | $+1971.78 | PASSES |
| Lean (bet the side BTC is on now) | 8230 | 75.7% | 74.8% | +0.009 | -0.000 to +0.017 | $+701.52 | NO EDGE |
| Edge (model beats the ask by 3c+) | 5137 | 32.3% | 28.5% | +0.038 | +0.027 to +0.048 | $+1930.39 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 293 | 85.7% | 72.2% | +0.135 | +0.095 to +0.175 | $+395.24 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1662 vs market 0.1684 -> **model is sharper**

## 2:00 left (9341 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8767 | 61.7% | 59.2% | +0.025 | +0.017 to +0.032 | $+2147.98 | PASSES |
| Lean (bet the side BTC is on now) | 8642 | 81.6% | 79.6% | +0.020 | +0.013 to +0.028 | $+1754.66 | PASSES |
| Edge (model beats the ask by 3c+) | 6993 | 22.5% | 20.2% | +0.023 | +0.015 to +0.031 | $+1615.26 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 278 | 90.3% | 72.2% | +0.181 | +0.146 to +0.216 | $+503.59 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1307 vs market 0.1308 -> **model is sharper**

## 1:00 left (9380 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7101 | 50.4% | 47.3% | +0.031 | +0.024 to +0.038 | $+2195.15 | PASSES |
| Lean (bet the side BTC is on now) | 5958 | 86.5% | 81.4% | +0.051 | +0.043 to +0.059 | $+3042.32 | PASSES |
| Edge (model beats the ask by 3c+) | 8273 | 14.6% | 12.0% | +0.027 | +0.021 to +0.032 | $+2194.49 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0844 vs market 0.0895 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9825, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9823, bias $-1.46, sd $30.90 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 10363 | 5351 | 55% | 57% |
| 60%-70% | 9398 | 5777 | 65% | 71% |
| 70%-80% | 7581 | 5223 | 75% | 83% |
| 80%-90% | 15267 | 7194 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9811 | 42440 | 0.1533 | 0.1566 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9859 (9811 with decision logging, v16+)
- Markets with a signal: 2718
- Alerts attempted: 1276 · delivered: 1239 · delivery failed: 37
- Simulated fills (quote available, size not verified): 327
- Expired alerts: 912 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1087 markets, would have won 756, +1077.54 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 468 markets, would have won 375, +1266.36 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 10 markets, would have won 5, -3.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 61 markets, would have won 51, +119.29 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1181/1239 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 10339 · valid comparisons: 9372
- Missing/untrusted: 203 sampling gaps (>6s hole or <20 samples), 726 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.72, typical gap $14.09, worst $559.71
- Coinbase would have named the wrong winner: 197/9372 (2.1%)
- Rounds settling within $10 of the target: 1241, wrong winner 182 (15%)
- Rounds settling within $25 of the target: 2957, wrong winner 193 (7%)
- Rounds settling within $50 of the target: 5080, wrong winner 193 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1238 (goal: 300)
- Simulated paper trades: 327 · no-trade (expired/unconfirmed): 911
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 138/327 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -324.28 at $10 a trade · max drawdown: -447.03

## Ticket speed (measured, not assumed)

- Tickets: 1276
- Coinbase trade -> we received it: median 1009 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 67 ms (worst 614)
- Decision -> Discord accepted: median 1613 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 652/1238 | 586 | 0 | +727.22 |
| 10s | 570/1238 | 668 | 0 | +532.71 |
| 20s | 434/1238 | 804 | 0 | +37.40 |
| 30s | 327/1238 | 911 | 0 | -324.28 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 941 · loops: 1552360 · loops over 5s: 99 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

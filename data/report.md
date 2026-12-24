# polybot report

Updated 2026-12-24 16:08 UTC | 38069 checkpoints logged | 34681 graded | 7734 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7686 settled rounds observed · 1040 alerts (1017 delivered) · **261 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 154/7340 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 769
2. **Model vs market accuracy (Brier, lower is better):** model 0.1534 vs market 0.1572 on 7686 rounds -> model sharper
3. **Simulated profit after fees:** -322.98 on 261 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.68 to +0.20
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 261 trades at the live 0.11 coefficient -345.34 · zero fee -181.60. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 503/1017 · 10s 438/1017 · 20s 358/1017 · 30s 261/1017
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 738 runs, stalls over 5s 73/1217490 loops, longest BTC price gap 1162.7s · checks with no market quote 3277/37797 (book fallback used 13021) · bad close samples 168 · undelivered alerts 23 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 261/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 261/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 622/1015 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 261 tickets at every delay (right 107/261): 5s -417.82 · 10s -424.22 · 20s -410.93 · 30s -322.98. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 241, of which right 164/241. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6324 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6278 | 66.0% | 65.4% | +0.007 | -0.005 to +0.018 | $+421.49 | NO EDGE |
| Lean (bet the side BTC is on now) | 6287 | 67.9% | 67.6% | +0.003 | -0.008 to +0.015 | $+211.82 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3110 | 44.9% | 38.5% | +0.065 | +0.049 to +0.080 | $+2010.99 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1234 | 63.6% | 50.7% | +0.129 | +0.103 to +0.156 | $+1596.07 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2096 -> **model is sharper**

## 3:30 left (6716 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6655 | 66.0% | 64.3% | +0.017 | +0.007 to +0.027 | $+1136.24 | PASSES |
| Lean (bet the side BTC is on now) | 6668 | 72.6% | 71.8% | +0.009 | -0.002 to +0.019 | $+571.86 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3796 | 38.2% | 33.1% | +0.051 | +0.037 to +0.064 | $+1923.42 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 738 | 63.3% | 50.9% | +0.124 | +0.090 to +0.158 | $+912.96 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1838 vs market 0.1886 -> **model is sharper**

## 3:00 left (6879 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6787 | 66.3% | 63.6% | +0.027 | +0.017 to +0.037 | $+1821.57 | PASSES |
| Lean (bet the side BTC is on now) | 6803 | 75.8% | 75.1% | +0.007 | -0.003 to +0.017 | $+466.09 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4266 | 32.1% | 28.3% | +0.038 | +0.026 to +0.050 | $+1630.03 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 249 | 85.5% | 72.2% | +0.134 | +0.090 to +0.178 | $+332.75 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1656 vs market 0.1678 -> **model is sharper**

## 2:00 left (7417 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6953 | 62.0% | 59.5% | +0.026 | +0.017 to +0.034 | $+1783.00 | PASSES |
| Lean (bet the side BTC is on now) | 6859 | 82.3% | 79.9% | +0.024 | +0.016 to +0.033 | $+1658.10 | PASSES |
| Edge (model beats the ask by 3c+) | 5529 | 22.0% | 19.9% | +0.020 | +0.012 to +0.029 | $+1124.91 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 213 | 91.1% | 72.4% | +0.186 | +0.147 to +0.226 | $+397.11 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1286 vs market 0.1291 -> **model is sharper**

## 1:00 left (7345 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5529 | 50.0% | 46.9% | +0.030 | +0.022 to +0.038 | $+1663.03 | PASSES |
| Lean (bet the side BTC is on now) | 4624 | 86.7% | 81.7% | +0.050 | +0.041 to +0.060 | $+2323.95 | PASSES |
| Edge (model beats the ask by 3c+) | 6462 | 14.8% | 11.9% | +0.029 | +0.023 to +0.035 | $+1860.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0829 vs market 0.0890 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7700, bias $-0.00, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7698, bias $-1.47, sd $33.79 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8454 | 4336 | 55% | 57% |
| 60%-70% | 7691 | 4710 | 65% | 71% |
| 70%-80% | 6150 | 4206 | 75% | 83% |
| 80%-90% | 12375 | 5717 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7686 | 34501 | 0.1534 | 0.1572 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7734 (7686 with decision logging, v16+)
- Markets with a signal: 2228
- Alerts attempted: 1040 · delivered: 1017 · delivery failed: 23
- Simulated fills (quote available, size not verified): 261
- Expired alerts: 756 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 898 markets, would have won 621, +870.85 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 393 markets, would have won 316, +1077.54 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 6 markets, would have won 2, -11.45 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 47 markets, would have won 37, +71.42 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 964/1017 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8109 · valid comparisons: 7340
- Missing/untrusted: 168 sampling gaps (>6s hole or <20 samples), 563 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.79, typical gap $15.77, worst $559.71
- Coinbase would have named the wrong winner: 154/7340 (2.1%)
- Rounds settling within $10 of the target: 870, wrong winner 143 (16%)
- Rounds settling within $25 of the target: 2165, wrong winner 150 (7%)
- Rounds settling within $50 of the target: 3781, wrong winner 150 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1015 (goal: 300)
- Simulated paper trades: 261 · no-trade (expired/unconfirmed): 754
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 107/261 = 41% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -322.98 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1040
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1619 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 502/1015 | 513 | 0 | +517.68 |
| 10s | 437/1015 | 578 | 0 | +369.01 |
| 20s | 358/1015 | 657 | 0 | +6.88 |
| 30s | 261/1015 | 754 | 0 | -322.98 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 738 · loops: 1217490 · loops over 5s: 73 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

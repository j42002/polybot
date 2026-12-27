# polybot report

Updated 2026-12-27 02:12 UTC | 41251 checkpoints logged | 37375 graded | 8383 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8335 settled rounds observed · 1123 alerts (1095 delivered) · **280 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 166/7957 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 822
2. **Model vs market accuracy (Brier, lower is better):** model 0.1538 vs market 0.1575 on 8335 rounds -> model sharper
3. **Simulated profit after fees:** -307.38 on 280 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.49 to +0.29
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 280 trades at the live 0.11 coefficient -331.13 · zero fee -157.22. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 551/1095 · 10s 481/1095 · 20s 382/1095 · 30s 280/1095
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 799 runs, stalls over 5s 84/1318112 loops, longest BTC price gap 1162.7s · checks with no market quote 3765/40979 (book fallback used 14018) · bad close samples 179 · undelivered alerts 28 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 280/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 280/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 672/1094 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 280 tickets at every delay (right 117/280): 5s -395.71 · 10s -402.09 · 20s -395.15 · 30s -307.38. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 271, of which right 184/271. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6795 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6748 | 66.0% | 65.3% | +0.007 | -0.004 to +0.018 | $+466.38 | NO EDGE |
| Lean (bet the side BTC is on now) | 6758 | 67.9% | 67.5% | +0.003 | -0.007 to +0.014 | $+235.39 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3334 | 45.1% | 38.6% | +0.065 | +0.050 to +0.080 | $+2165.21 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1322 | 63.8% | 50.7% | +0.131 | +0.106 to +0.156 | $+1732.75 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2099 -> **model is sharper**

## 3:30 left (7215 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7152 | 66.0% | 64.3% | +0.017 | +0.007 to +0.027 | $+1224.33 | PASSES |
| Lean (bet the side BTC is on now) | 7167 | 72.6% | 71.7% | +0.009 | -0.001 to +0.019 | $+634.84 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4066 | 38.2% | 33.3% | +0.050 | +0.037 to +0.063 | $+2017.90 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 808 | 62.9% | 50.8% | +0.121 | +0.088 to +0.153 | $+974.74 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1885 -> **model is sharper**

## 3:00 left (7395 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7302 | 66.1% | 63.4% | +0.026 | +0.017 to +0.035 | $+1901.15 | PASSES |
| Lean (bet the side BTC is on now) | 7318 | 75.7% | 75.0% | +0.007 | -0.002 to +0.017 | $+538.29 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4554 | 32.1% | 28.4% | +0.038 | +0.026 to +0.049 | $+1710.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 263 | 85.9% | 72.2% | +0.137 | +0.095 to +0.179 | $+360.15 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1662 vs market 0.1685 -> **model is sharper**

## 2:00 left (8008 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7521 | 61.9% | 59.4% | +0.025 | +0.017 to +0.033 | $+1888.59 | PASSES |
| Lean (bet the side BTC is on now) | 7416 | 81.9% | 79.7% | +0.022 | +0.013 to +0.030 | $+1615.83 | PASSES |
| Edge (model beats the ask by 3c+) | 5949 | 22.3% | 20.1% | +0.023 | +0.014 to +0.031 | $+1342.42 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 232 | 90.1% | 72.3% | +0.178 | +0.139 to +0.217 | $+412.46 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1299 vs market 0.1307 -> **model is sharper**

## 1:00 left (7962 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6030 | 50.3% | 47.2% | +0.030 | +0.023 to +0.038 | $+1824.07 | PASSES |
| Lean (bet the side BTC is on now) | 5049 | 86.8% | 81.8% | +0.050 | +0.041 to +0.059 | $+2522.94 | PASSES |
| Edge (model beats the ask by 3c+) | 7001 | 14.6% | 11.9% | +0.027 | +0.021 to +0.033 | $+1890.92 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0832 vs market 0.0887 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8349, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=8347, bias $-1.44, sd $32.80 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9167 | 4691 | 55% | 57% |
| 60%-70% | 8311 | 5084 | 65% | 71% |
| 70%-80% | 6614 | 4535 | 75% | 83% |
| 80%-90% | 13272 | 6161 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8335 | 37195 | 0.1538 | 0.1575 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8383 (8335 with decision logging, v16+)
- Markets with a signal: 2407
- Alerts attempted: 1123 · delivered: 1095 · delivery failed: 28
- Simulated fills (quote available, size not verified): 280
- Expired alerts: 815 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 964 markets, would have won 665, +924.22 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 423 markets, would have won 339, +1148.84 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 53 markets, would have won 43, +92.32 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1040/1095 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8779 · valid comparisons: 7957
- Missing/untrusted: 179 sampling gaps (>6s hole or <20 samples), 605 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.71, typical gap $15.17, worst $559.71
- Coinbase would have named the wrong winner: 166/7957 (2.1%)
- Rounds settling within $10 of the target: 982, wrong winner 155 (16%)
- Rounds settling within $25 of the target: 2402, wrong winner 162 (7%)
- Rounds settling within $50 of the target: 4168, wrong winner 162 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1094 (goal: 300)
- Simulated paper trades: 280 · no-trade (expired/unconfirmed): 814
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 117/280 = 42% vs break-even 45.7% (price paid + fee)
- Paper P&L after fees: -307.38 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1123
- Coinbase trade -> we received it: median 1002 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 551/1094 | 543 | 0 | +629.23 |
| 10s | 481/1094 | 613 | 0 | +440.00 |
| 20s | 382/1094 | 712 | 0 | -1.12 |
| 30s | 280/1094 | 814 | 0 | -307.38 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 799 · loops: 1318112 · loops over 5s: 84 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

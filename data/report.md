# polybot report

Updated 2026-12-26 02:24 UTC | 39952 checkpoints logged | 36533 graded | 8122 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8074 settled rounds observed · 1105 alerts (1079 delivered) · **273 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 159/7706 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 799
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1575 on 8074 rounds -> model sharper
3. **Simulated profit after fees:** -279.79 on 273 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.43 to +0.38
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 273 trades at the live 0.11 coefficient -302.99 · zero fee -133.05. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 539/1079 · 10s 470/1079 · 20s 373/1079 · 30s 273/1079
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 774 runs, stalls over 5s 82/1276870 loops, longest BTC price gap 1162.7s · checks with no market quote 3310/39680 (book fallback used 13883) · bad close samples 175 · undelivered alerts 26 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 273/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 273/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 665/1078 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 273 tickets at every delay (right 115/273): 5s -368.31 · 10s -374.69 · 20s -367.74 · 30s -279.79. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 266, of which right 181/266. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6693 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6647 | 66.0% | 65.3% | +0.007 | -0.004 to +0.018 | $+468.06 | NO EDGE |
| Lean (bet the side BTC is on now) | 6656 | 68.0% | 67.5% | +0.004 | -0.007 to +0.015 | $+282.39 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3288 | 45.2% | 38.6% | +0.066 | +0.051 to +0.081 | $+2175.72 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1307 | 64.0% | 50.8% | +0.132 | +0.107 to +0.158 | $+1725.47 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2098 -> **model is sharper**

## 3:30 left (7091 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7030 | 66.0% | 64.3% | +0.017 | +0.007 to +0.027 | $+1196.47 | PASSES |
| Lean (bet the side BTC is on now) | 7043 | 72.6% | 71.8% | +0.009 | -0.002 to +0.019 | $+598.97 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4009 | 38.3% | 33.2% | +0.051 | +0.038 to +0.064 | $+2049.96 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 790 | 63.3% | 50.8% | +0.124 | +0.092 to +0.157 | $+983.10 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1838 vs market 0.1885 -> **model is sharper**

## 3:00 left (7253 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7160 | 66.1% | 63.5% | +0.026 | +0.017 to +0.036 | $+1868.60 | PASSES |
| Lean (bet the side BTC is on now) | 7176 | 75.7% | 75.0% | +0.007 | -0.003 to +0.016 | $+495.05 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4476 | 32.2% | 28.3% | +0.039 | +0.028 to +0.051 | $+1750.20 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 259 | 85.7% | 72.2% | +0.135 | +0.092 to +0.178 | $+350.57 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1684 -> **model is sharper**

## 2:00 left (7786 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7304 | 62.1% | 59.5% | +0.026 | +0.018 to +0.034 | $+1916.13 | PASSES |
| Lean (bet the side BTC is on now) | 7201 | 82.1% | 79.8% | +0.022 | +0.014 to +0.031 | $+1610.50 | PASSES |
| Edge (model beats the ask by 3c+) | 5805 | 22.2% | 20.0% | +0.022 | +0.013 to +0.031 | $+1273.76 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 222 | 91.0% | 72.3% | +0.187 | +0.149 to +0.225 | $+415.26 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1290 vs market 0.1296 -> **model is sharper**

## 1:00 left (7710 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5817 | 50.0% | 47.0% | +0.030 | +0.022 to +0.038 | $+1754.04 | PASSES |
| Lean (bet the side BTC is on now) | 4863 | 86.9% | 81.8% | +0.051 | +0.041 to +0.060 | $+2466.15 | PASSES |
| Edge (model beats the ask by 3c+) | 6781 | 14.7% | 11.9% | +0.028 | +0.022 to +0.034 | $+1913.73 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0827 vs market 0.0887 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8088, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=8086, bias $-1.46, sd $33.24 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8943 | 4575 | 55% | 57% |
| 60%-70% | 8122 | 4965 | 65% | 71% |
| 70%-80% | 6458 | 4416 | 75% | 83% |
| 80%-90% | 12999 | 6007 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8074 | 36353 | 0.1536 | 0.1575 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8122 (8074 with decision logging, v16+)
- Markets with a signal: 2364
- Alerts attempted: 1105 · delivered: 1079 · delivery failed: 26
- Simulated fills (quote available, size not verified): 273
- Expired alerts: 806 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 942 markets, would have won 650, +910.09 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 418 markets, would have won 336, +1147.27 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 7 markets, would have won 3, -5.16 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 53 markets, would have won 43, +92.32 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1024/1079 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8505 · valid comparisons: 7706
- Missing/untrusted: 175 sampling gaps (>6s hole or <20 samples), 586 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.78, typical gap $15.41, worst $559.71
- Coinbase would have named the wrong winner: 159/7706 (2.1%)
- Rounds settling within $10 of the target: 917, wrong winner 148 (16%)
- Rounds settling within $25 of the target: 2276, wrong winner 155 (7%)
- Rounds settling within $50 of the target: 3976, wrong winner 155 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1078 (goal: 300)
- Simulated paper trades: 273 · no-trade (expired/unconfirmed): 805
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 115/273 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -279.79 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1105
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1618 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 539/1078 | 539 | 0 | +637.69 |
| 10s | 470/1078 | 608 | 0 | +462.89 |
| 20s | 373/1078 | 705 | 0 | +18.68 |
| 30s | 273/1078 | 805 | 0 | -279.79 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 774 · loops: 1276870 · loops over 5s: 82 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

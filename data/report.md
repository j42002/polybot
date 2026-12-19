# polybot report

Updated 2026-12-19 21:26 UTC | 31964 checkpoints logged | 29618 graded | 6499 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6451 settled rounds observed · 854 alerts (838 delivered) · **222 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 137/6160 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 629
2. **Model vs market accuracy (Brier, lower is better):** model 0.1537 vs market 0.1573 on 6451 rounds -> model sharper
3. **Simulated profit after fees:** -178.67 on 222 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.39 to +0.78
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 222 trades at the live 0.11 coefficient -197.86 · zero fee -57.18. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 418/838 · 10s 376/838 · 20s 316/838 · 30s 222/838
5. **Max drawdown:** -263.51
6. **Loop health and missing data:** 618 runs, stalls over 5s 60/1019537 loops, longest BTC price gap 1162.7s · checks with no market quote 2232/31692 (book fallback used 11161) · bad close samples 143 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 222/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 222/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 514/837 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 222 tickets at every delay (right 95/222): 5s -265.13 · 10s -270.70 · 20s -264.31 · 30s -178.67. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 196, of which right 136/196. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5496 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5451 | 66.0% | 65.6% | +0.004 | -0.008 to +0.016 | $+206.13 | NO EDGE |
| Lean (bet the side BTC is on now) | 5459 | 68.0% | 67.9% | +0.002 | -0.010 to +0.014 | $+93.61 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2689 | 44.1% | 37.9% | +0.062 | +0.045 to +0.079 | $+1668.75 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1032 | 63.6% | 50.6% | +0.130 | +0.101 to +0.159 | $+1338.92 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2033 vs market 0.2089 -> **model is sharper**

## 3:30 left (5816 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5757 | 65.8% | 64.6% | +0.012 | +0.001 to +0.024 | $+712.76 | PASSES |
| Lean (bet the side BTC is on now) | 5769 | 72.8% | 72.0% | +0.007 | -0.004 to +0.019 | $+429.99 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3295 | 37.0% | 32.5% | +0.045 | +0.031 to +0.059 | $+1480.61 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 623 | 63.2% | 51.0% | +0.123 | +0.086 to +0.159 | $+763.85 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1838 vs market 0.1876 -> **model is sharper**

## 3:00 left (5914 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5827 | 66.1% | 63.7% | +0.024 | +0.014 to +0.035 | $+1412.37 | PASSES |
| Lean (bet the side BTC is on now) | 5841 | 75.8% | 75.4% | +0.004 | -0.006 to +0.015 | $+251.88 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3711 | 31.6% | 27.8% | +0.038 | +0.025 to +0.051 | $+1407.21 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 214 | 84.1% | 72.3% | +0.118 | +0.069 to +0.168 | $+253.10 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1656 vs market 0.1682 -> **model is sharper**

## 2:00 left (6228 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5808 | 61.8% | 59.4% | +0.024 | +0.015 to +0.033 | $+1389.06 | PASSES |
| Lean (bet the side BTC is on now) | 5728 | 82.3% | 80.1% | +0.022 | +0.013 to +0.031 | $+1257.14 | PASSES |
| Edge (model beats the ask by 3c+) | 4670 | 21.5% | 19.5% | +0.020 | +0.011 to +0.030 | $+938.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 172 | 91.9% | 72.8% | +0.191 | +0.149 to +0.233 | $+328.52 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1280 vs market 0.1282 -> **model is sharper**

## 1:00 left (6164 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4595 | 49.3% | 46.4% | +0.029 | +0.021 to +0.038 | $+1351.90 | PASSES |
| Lean (bet the side BTC is on now) | 3827 | 86.7% | 81.7% | +0.050 | +0.039 to +0.060 | $+1906.36 | PASSES |
| Edge (model beats the ask by 3c+) | 5430 | 14.8% | 11.8% | +0.030 | +0.023 to +0.037 | $+1638.57 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0822 vs market 0.0890 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6465, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6463, bias $-1.75, sd $35.44 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7147 | 3668 | 55% | 57% |
| 60%-70% | 6626 | 4017 | 65% | 70% |
| 70%-80% | 5273 | 3582 | 75% | 83% |
| 80%-90% | 10561 | 4842 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6451 | 29438 | 0.1537 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6499 (6451 with decision logging, v16+)
- Markets with a signal: 1862
- Alerts attempted: 854 · delivered: 838 · delivery failed: 16
- Simulated fills (quote available, size not verified): 222
- Expired alerts: 616 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 769 markets, would have won 531, +754.04 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 332 markets, would have won 265, +894.90 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 33 markets, would have won 25, +44.55 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 787/838 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6789 · valid comparisons: 6160
- Missing/untrusted: 143 sampling gaps (>6s hole or <20 samples), 448 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.02, typical gap $17.15, worst $559.71
- Coinbase would have named the wrong winner: 137/6160 (2.2%)
- Rounds settling within $10 of the target: 708, wrong winner 126 (18%)
- Rounds settling within $25 of the target: 1727, wrong winner 133 (8%)
- Rounds settling within $50 of the target: 3049, wrong winner 133 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 837 (goal: 300)
- Simulated paper trades: 222 · no-trade (expired/unconfirmed): 615
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 95/222 = 43% vs break-even 44.6% (price paid + fee)
- Paper P&L after fees: -178.67 at $10 a trade · max drawdown: -263.51

## Ticket speed (measured, not assumed)

- Tickets: 854
- Coinbase trade -> we received it: median 995 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 385)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 418/837 | 419 | 0 | +563.54 |
| 10s | 376/837 | 461 | 0 | +477.17 |
| 20s | 316/837 | 521 | 0 | +166.94 |
| 30s | 222/837 | 615 | 0 | -178.67 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 618 · loops: 1019537 · loops over 5s: 60 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

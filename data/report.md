# polybot report

Updated 2026-12-15 10:07 UTC | 26382 checkpoints logged | 25070 graded | 5363 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5315 settled rounds observed · 753 alerts (738 delivered) · **194 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 120/5080 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 469
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1582 on 5315 rounds -> model sharper
3. **Simulated profit after fees:** -147.35 on 194 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.41 to +0.90
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 194 trades at the live 0.11 coefficient -164.02 · zero fee -41.90. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 356/738 · 10s 326/738 · 20s 280/738 · 30s 194/738
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 505 runs, stalls over 5s 50/833110 loops, longest BTC price gap 21.8s · checks with no market quote 1198/26110 (book fallback used 9818) · bad close samples 106 · undelivered alerts 15 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 194/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 194/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 450/737 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 194 tickets at every delay (right 85/194): 5s -203.53 · 10s -209.72 · 20s -203.31 · 30s -147.35. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 162, of which right 111/162. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4762 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4722 | 66.3% | 65.6% | +0.007 | -0.006 to +0.020 | $+315.80 | NO EDGE |
| Lean (bet the side BTC is on now) | 4725 | 67.9% | 67.8% | +0.000 | -0.013 to +0.013 | $+20.53 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2341 | 44.6% | 38.1% | +0.065 | +0.047 to +0.083 | $+1521.35 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 898 | 63.5% | 50.7% | +0.128 | +0.097 to +0.159 | $+1148.92 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2096 -> **model is sharper**

## 3:30 left (5026 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4974 | 66.3% | 64.5% | +0.019 | +0.007 to +0.031 | $+937.53 | PASSES |
| Lean (bet the side BTC is on now) | 4980 | 72.6% | 71.9% | +0.007 | -0.005 to +0.019 | $+333.49 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2853 | 37.3% | 32.7% | +0.046 | +0.030 to +0.061 | $+1301.16 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 550 | 62.4% | 51.5% | +0.109 | +0.070 to +0.148 | $+599.83 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1837 vs market 0.1875 -> **model is sharper**

## 3:00 left (5079 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5002 | 66.2% | 63.5% | +0.028 | +0.016 to +0.039 | $+1379.87 | PASSES |
| Lean (bet the side BTC is on now) | 5009 | 75.8% | 75.3% | +0.005 | -0.007 to +0.016 | $+242.08 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3196 | 32.3% | 28.1% | +0.042 | +0.029 to +0.056 | $+1353.78 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 185 | 83.8% | 72.1% | +0.116 | +0.063 to +0.170 | $+215.32 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1655 vs market 0.1687 -> **model is sharper**

## 2:00 left (5123 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4773 | 61.8% | 59.5% | +0.022 | +0.012 to +0.032 | $+1062.26 | PASSES |
| Lean (bet the side BTC is on now) | 4693 | 82.5% | 80.2% | +0.023 | +0.013 to +0.033 | $+1085.08 | PASSES |
| Edge (model beats the ask by 3c+) | 3825 | 21.0% | 19.4% | +0.016 | +0.006 to +0.027 | $+628.71 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 133 | 91.7% | 73.1% | +0.186 | +0.138 to +0.234 | $+247.58 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1275 vs market 0.1271 -> **market is sharper**

## 1:00 left (5080 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3768 | 49.6% | 46.5% | +0.031 | +0.021 to +0.041 | $+1164.00 | PASSES |
| Lean (bet the side BTC is on now) | 3117 | 86.9% | 81.8% | +0.051 | +0.040 to +0.063 | $+1598.49 | PASSES |
| Edge (model beats the ask by 3c+) | 4473 | 14.7% | 11.7% | +0.030 | +0.022 to +0.037 | $+1325.38 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0811 vs market 0.0883 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5329, bias $-0.01, sd $0.22 (set BASIS_SD near 0)
- spot at open: n=5328, bias $-2.83, sd $32.81 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6135 | 3122 | 55% | 57% |
| 60%-70% | 5631 | 3389 | 65% | 70% |
| 70%-80% | 4484 | 3020 | 75% | 83% |
| 80%-90% | 8809 | 4005 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5315 | 24890 | 0.1544 | 0.1582 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5363 (5315 with decision logging, v16+)
- Markets with a signal: 1608
- Alerts attempted: 753 · delivered: 738 · delivery failed: 15
- Simulated fills (quote available, size not verified): 194
- Expired alerts: 544 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 651 markets, would have won 441, +563.58 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 283 markets, would have won 227, +775.81 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 30 markets, would have won 22, +33.90 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 687/738 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5549 · valid comparisons: 5080
- Missing/untrusted: 106 sampling gaps (>6s hole or <20 samples), 325 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.84, typical gap $7.55, worst $359.05
- Coinbase would have named the wrong winner: 120/5080 (2.4%)
- Rounds settling within $10 of the target: 570, wrong winner 114 (20%)
- Rounds settling within $25 of the target: 1401, wrong winner 120 (9%)
- Rounds settling within $50 of the target: 2487, wrong winner 120 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 737 (goal: 300)
- Simulated paper trades: 194 · no-trade (expired/unconfirmed): 543
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 85/194 = 44% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -147.35 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 753
- Coinbase trade -> we received it: median 990 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 356/737 | 381 | 0 | +455.23 |
| 10s | 326/737 | 411 | 0 | +409.51 |
| 20s | 280/737 | 457 | 0 | +178.44 |
| 30s | 194/737 | 543 | 0 | -147.35 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 505 · loops: 833110 · loops over 5s: 50 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

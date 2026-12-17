# polybot report

Updated 2026-12-17 22:51 UTC | 29462 checkpoints logged | 27880 graded | 5994 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5946 settled rounds observed · 820 alerts (804 delivered) · **211 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 125/5677 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 575
2. **Model vs market accuracy (Brier, lower is better):** model 0.1547 vs market 0.1585 on 5946 rounds -> model sharper
3. **Simulated profit after fees:** -155.99 on 211 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.34 to +0.86
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 211 trades at the live 0.11 coefficient -174.17 · zero fee -40.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 401/804 · 10s 362/804 · 20s 305/804 · 30s 211/804
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 569 runs, stalls over 5s 54/938700 loops, longest BTC price gap 21.8s · checks with no market quote 1468/29190 (book fallback used 10909) · bad close samples 120 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 211/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 211/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 494/803 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 211 tickets at every delay (right 92/211): 5s -225.36 · 10s -231.53 · 20s -225.12 · 30s -155.99. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 190, of which right 132/190. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5284 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5244 | 66.0% | 65.7% | +0.003 | -0.010 to +0.015 | $+133.27 | NO EDGE |
| Lean (bet the side BTC is on now) | 5247 | 68.0% | 67.9% | +0.001 | -0.012 to +0.013 | $+41.21 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2584 | 44.2% | 37.8% | +0.064 | +0.046 to +0.081 | $+1642.08 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 982 | 63.7% | 50.6% | +0.132 | +0.102 to +0.161 | $+1291.93 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2094 -> **model is sharper**

## 3:30 left (5558 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5505 | 65.9% | 64.6% | +0.014 | +0.002 to +0.025 | $+750.91 | PASSES |
| Lean (bet the side BTC is on now) | 5511 | 72.6% | 72.0% | +0.006 | -0.006 to +0.017 | $+312.64 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3158 | 36.8% | 32.3% | +0.045 | +0.030 to +0.059 | $+1414.16 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 591 | 62.9% | 51.1% | +0.118 | +0.080 to +0.156 | $+698.96 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1881 -> **model is sharper**

## 3:00 left (5625 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5544 | 66.2% | 63.7% | +0.025 | +0.014 to +0.036 | $+1386.29 | PASSES |
| Lean (bet the side BTC is on now) | 5552 | 75.8% | 75.4% | +0.004 | -0.007 to +0.015 | $+236.13 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3527 | 31.7% | 27.8% | +0.039 | +0.026 to +0.052 | $+1383.80 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 202 | 84.2% | 72.1% | +0.120 | +0.069 to +0.171 | $+242.81 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1687 -> **model is sharper**

## 2:00 left (5734 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5350 | 61.8% | 59.6% | +0.022 | +0.013 to +0.032 | $+1188.36 | PASSES |
| Lean (bet the side BTC is on now) | 5264 | 82.4% | 80.3% | +0.021 | +0.012 to +0.031 | $+1129.89 | PASSES |
| Edge (model beats the ask by 3c+) | 4298 | 21.5% | 19.4% | +0.021 | +0.011 to +0.031 | $+901.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 153 | 92.2% | 72.7% | +0.195 | +0.151 to +0.238 | $+297.90 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1281 vs market 0.1287 -> **model is sharper**

## 1:00 left (5679 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4228 | 49.2% | 46.5% | +0.028 | +0.019 to +0.037 | $+1176.17 | PASSES |
| Lean (bet the side BTC is on now) | 3512 | 86.7% | 81.9% | +0.048 | +0.037 to +0.059 | $+1689.99 | PASSES |
| Edge (model beats the ask by 3c+) | 5006 | 14.8% | 11.8% | +0.031 | +0.024 to +0.038 | $+1535.88 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0820 vs market 0.0891 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5960, bias $-0.01, sd $0.21 (set BASIS_SD near 0)
- spot at open: n=5959, bias $-2.70, sd $32.08 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6789 | 3470 | 55% | 58% |
| 60%-70% | 6300 | 3793 | 65% | 70% |
| 70%-80% | 4978 | 3366 | 75% | 83% |
| 80%-90% | 9802 | 4470 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5946 | 27700 | 0.1547 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5994 (5946 with decision logging, v16+)
- Markets with a signal: 1761
- Alerts attempted: 820 · delivered: 804 · delivery failed: 16
- Simulated fills (quote available, size not verified): 211
- Expired alerts: 593 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 721 markets, would have won 494, +684.87 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 305 markets, would have won 246, +844.02 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 753/804 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6252 · valid comparisons: 5677
- Missing/untrusted: 120 sampling gaps (>6s hole or <20 samples), 417 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.75, typical gap $7.20, worst $359.05
- Coinbase would have named the wrong winner: 125/5677 (2.2%)
- Rounds settling within $10 of the target: 642, wrong winner 119 (19%)
- Rounds settling within $25 of the target: 1571, wrong winner 125 (8%)
- Rounds settling within $50 of the target: 2783, wrong winner 125 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 803 (goal: 300)
- Simulated paper trades: 211 · no-trade (expired/unconfirmed): 592
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 92/211 = 44% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -155.99 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 820
- Coinbase trade -> we received it: median 990 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 385)
- Decision -> Discord accepted: median 1615 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 401/803 | 402 | 0 | +587.20 |
| 10s | 362/803 | 441 | 0 | +484.42 |
| 20s | 305/803 | 498 | 0 | +206.13 |
| 30s | 211/803 | 592 | 0 | -155.99 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 569 · loops: 938700 · loops over 5s: 54 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

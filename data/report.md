# polybot report

Updated 2026-12-10 05:51 UTC | 19705 checkpoints logged | 18985 graded | 4014 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3966 settled rounds observed · 604 alerts (596 delivered) · **154 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 94/3790 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 318
2. **Model vs market accuracy (Brier, lower is better):** model 0.1545 vs market 0.1584 on 3966 rounds -> model sharper
3. **Simulated profit after fees:** -189.45 on 154 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.08 to +0.62
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 154 trades at the live 0.11 coefficient -202.70 · zero fee -105.66. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 268/596 · 10s 248/596 · 20s 211/596 · 30s 154/596
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 374 runs, stalls over 5s 33/617007 loops, longest BTC price gap 21.8s · checks with no market quote 606/19433 (book fallback used 7452) · bad close samples 78 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 154/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 154/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 362/595 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 154 tickets at every delay (right 64/154): 5s -228.51 · 10s -236.30 · 20s -223.62 · 30s -189.45. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 114, of which right 80/114. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3625 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3588 | 66.1% | 65.4% | +0.006 | -0.009 to +0.021 | $+224.84 | NO EDGE |
| Lean (bet the side BTC is on now) | 3591 | 67.8% | 67.6% | +0.002 | -0.013 to +0.017 | $+65.28 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1831 | 44.8% | 38.2% | +0.066 | +0.046 to +0.087 | $+1209.73 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 727 | 63.0% | 50.6% | +0.124 | +0.090 to +0.159 | $+904.40 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2045 vs market 0.2113 -> **model is sharper**

## 3:30 left (3838 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3790 | 66.3% | 64.4% | +0.019 | +0.005 to +0.033 | $+722.55 | PASSES |
| Lean (bet the side BTC is on now) | 3796 | 72.8% | 71.7% | +0.011 | -0.003 to +0.024 | $+402.01 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2207 | 38.0% | 33.0% | +0.050 | +0.033 to +0.068 | $+1113.16 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 429 | 62.9% | 51.5% | +0.115 | +0.071 to +0.159 | $+492.68 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1832 vs market 0.1875 -> **model is sharper**

## 3:00 left (3862 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3795 | 67.0% | 63.7% | +0.033 | +0.020 to +0.046 | $+1252.62 | PASSES |
| Lean (bet the side BTC is on now) | 3799 | 76.0% | 75.3% | +0.007 | -0.006 to +0.020 | $+249.65 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2452 | 31.8% | 28.1% | +0.037 | +0.021 to +0.052 | $+901.57 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 150 | 87.3% | 72.4% | +0.149 | +0.095 to +0.203 | $+223.75 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1647 vs market 0.1671 -> **model is sharper**

## 2:00 left (3859 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3564 | 61.5% | 59.2% | +0.023 | +0.011 to +0.034 | $+809.87 | PASSES |
| Lean (bet the side BTC is on now) | 3496 | 82.3% | 80.2% | +0.020 | +0.009 to +0.032 | $+715.94 | PASSES |
| Edge (model beats the ask by 3c+) | 2904 | 20.6% | 19.1% | +0.014 | +0.003 to +0.026 | $+414.79 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 97 | 90.7% | 73.0% | +0.177 | +0.119 to +0.236 | $+172.02 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1271 vs market 0.1261 -> **market is sharper**

## 1:00 left (3801 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2797 | 49.2% | 45.8% | +0.034 | +0.023 to +0.045 | $+956.18 | PASSES |
| Lean (bet the side BTC is on now) | 2288 | 86.4% | 81.3% | +0.051 | +0.038 to +0.065 | $+1176.41 | PASSES |
| Edge (model beats the ask by 3c+) | 3355 | 14.7% | 11.7% | +0.030 | +0.021 to +0.038 | $+1002.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0812 vs market 0.0889 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3983, bias $-0.01, sd $0.26 (set BASIS_SD near 0)
- spot at open: n=3982, bias $-4.05, sd $36.29 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4694 | 2369 | 55% | 57% |
| 60%-70% | 4195 | 2538 | 65% | 71% |
| 70%-80% | 3394 | 2276 | 75% | 82% |
| 80%-90% | 6691 | 2990 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3966 | 18805 | 0.1545 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4014 (3966 with decision logging, v16+)
- Markets with a signal: 1275
- Alerts attempted: 604 · delivered: 596 · delivery failed: 8
- Simulated fills (quote available, size not verified): 154
- Expired alerts: 442 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 503 markets, would have won 345, +471.44 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 234 markets, would have won 185, +622.66 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 23 markets, would have won 16, +16.83 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 552/596 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4108 · valid comparisons: 3790
- Missing/untrusted: 78 sampling gaps (>6s hole or <20 samples), 208 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.24, typical gap $8.11, worst $359.05
- Coinbase would have named the wrong winner: 94/3790 (2.5%)
- Rounds settling within $10 of the target: 391, wrong winner 88 (23%)
- Rounds settling within $25 of the target: 972, wrong winner 94 (10%)
- Rounds settling within $50 of the target: 1726, wrong winner 94 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 595 (goal: 300)
- Simulated paper trades: 154 · no-trade (expired/unconfirmed): 441
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 64/154 = 42% vs break-even 44.9% (price paid + fee)
- Paper P&L after fees: -189.45 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 604
- Coinbase trade -> we received it: median 975 ms (worst 11434)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1604 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 268/595 | 327 | 0 | +257.75 |
| 10s | 248/595 | 347 | 0 | +196.20 |
| 20s | 211/595 | 384 | 0 | +11.98 |
| 30s | 154/595 | 441 | 0 | -189.45 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 374 · loops: 617007 · loops over 5s: 33 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

# polybot report

Updated 2026-12-06 06:59 UTC | 14485 checkpoints logged | 13933 graded | 2948 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2900 settled rounds observed · 451 alerts (444 delivered) · **122 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 83/2800 valid rounds (3.0%) where Coinbase points at the wrong winner · missing 209
2. **Model vs market accuracy (Brier, lower is better):** model 0.1551 vs market 0.1581 on 2900 rounds -> model sharper
3. **Simulated profit after fees:** -163.64 on 122 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.39 to +0.70
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 122 trades at the live 0.11 coefficient -174.04 · zero fee -97.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 208/444 · 10s 196/444 · 20s 167/444 · 30s 122/444
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 274 runs, stalls over 5s 23/452027 loops, longest BTC price gap 21.8s · checks with no market quote 439/14213 (book fallback used 5658) · bad close samples 58 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 122/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 122/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 265/443 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 122 tickets at every delay (right 51/122): 5s -179.69 · 10s -184.89 · 20s -169.64 · 30s -163.64. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 86, of which right 59/86. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2660 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2648 | 67.0% | 65.3% | +0.017 | -0.000 to +0.035 | $+456.27 | NO EDGE |
| Lean (bet the side BTC is on now) | 2651 | 68.1% | 67.5% | +0.006 | -0.012 to +0.023 | $+154.17 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1367 | 45.8% | 39.1% | +0.067 | +0.043 to +0.091 | $+918.12 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 577 | 62.7% | 50.8% | +0.120 | +0.081 to +0.159 | $+691.22 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2103 -> **model is sharper**

## 3:30 left (2814 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2793 | 65.8% | 64.3% | +0.015 | -0.001 to +0.031 | $+427.76 | NO EDGE |
| Lean (bet the side BTC is on now) | 2799 | 72.7% | 71.6% | +0.011 | -0.005 to +0.027 | $+301.31 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1631 | 37.9% | 33.5% | +0.044 | +0.024 to +0.065 | $+720.78 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 318 | 61.0% | 51.2% | +0.098 | +0.046 to +0.150 | $+311.39 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1842 vs market 0.1877 -> **model is sharper**

## 3:00 left (2836 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2803 | 67.4% | 63.9% | +0.035 | +0.020 to +0.050 | $+972.32 | PASSES |
| Lean (bet the side BTC is on now) | 2806 | 76.0% | 75.2% | +0.007 | -0.008 to +0.023 | $+210.33 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1812 | 32.2% | 28.8% | +0.034 | +0.016 to +0.052 | $+619.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 123 | 87.0% | 72.1% | +0.149 | +0.088 to +0.209 | $+183.06 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1643 vs market 0.1666 -> **model is sharper**

## 2:00 left (2831 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2632 | 60.8% | 59.3% | +0.015 | +0.001 to +0.029 | $+391.80 | PASSES |
| Lean (bet the side BTC is on now) | 2583 | 81.9% | 80.3% | +0.017 | +0.003 to +0.031 | $+428.29 | PASSES |
| Edge (model beats the ask by 3c+) | 2143 | 20.6% | 19.6% | +0.010 | -0.004 to +0.024 | $+211.83 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 78 | 88.5% | 72.6% | +0.159 | +0.087 to +0.231 | $+124.02 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1286 vs market 0.1270 -> **market is sharper**

## 1:00 left (2792 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2052 | 49.4% | 46.2% | +0.032 | +0.019 to +0.045 | $+653.43 | PASSES |
| Lean (bet the side BTC is on now) | 1691 | 86.3% | 81.6% | +0.047 | +0.031 to +0.063 | $+796.14 | PASSES |
| Edge (model beats the ask by 3c+) | 2482 | 14.5% | 11.8% | +0.027 | +0.017 to +0.037 | $+673.26 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0833 vs market 0.0882 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2943, bias $-0.01, sd $0.30 (set BASIS_SD near 0)
- spot at open: n=2942, bias $-4.99, sd $39.08 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3385 | 1722 | 55% | 57% |
| 60%-70% | 3063 | 1853 | 65% | 71% |
| 70%-80% | 2524 | 1675 | 75% | 82% |
| 80%-90% | 4950 | 2198 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2900 | 13753 | 0.1551 | 0.1581 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2948 (2900 with decision logging, v16+)
- Markets with a signal: 991
- Alerts attempted: 451 · delivered: 444 · delivery failed: 7
- Simulated fills (quote available, size not verified): 122
- Expired alerts: 322 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 392 markets, would have won 263, +301.02 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 199 markets, would have won 156, +518.92 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 19 markets, would have won 13, +14.66 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 406/444 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3009 · valid comparisons: 2800
- Missing/untrusted: 58 sampling gaps (>6s hole or <20 samples), 143 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.43, typical gap $8.84, worst $359.05
- Coinbase would have named the wrong winner: 83/2800 (3.0%)
- Rounds settling within $10 of the target: 306, wrong winner 77 (25%)
- Rounds settling within $25 of the target: 761, wrong winner 83 (11%)
- Rounds settling within $50 of the target: 1332, wrong winner 83 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 443 (goal: 300)
- Simulated paper trades: 122 · no-trade (expired/unconfirmed): 321
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 51/122 = 42% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -163.64 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 451
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1576 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 208/443 | 235 | 0 | +157.10 |
| 10s | 196/443 | 247 | 0 | +125.36 |
| 20s | 167/443 | 276 | 0 | +0.52 |
| 30s | 122/443 | 321 | 0 | -163.64 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 274 · loops: 452027 · loops over 5s: 23 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

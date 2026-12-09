# polybot report

Updated 2026-12-09 08:02 UTC | 18502 checkpoints logged | 17817 graded | 3770 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3722 settled rounds observed · 552 alerts (545 delivered) · **145 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 91/3555 valid rounds (2.6%) where Coinbase points at the wrong winner · missing 300
2. **Model vs market accuracy (Brier, lower is better):** model 0.1541 vs market 0.1577 on 3722 rounds -> model sharper
3. **Simulated profit after fees:** -187.83 on 145 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.20 to +0.61
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 145 trades at the live 0.11 coefficient -200.28 · zero fee -109.13. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 253/545 · 10s 235/545 · 20s 199/545 · 30s 145/545
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 351 runs, stalls over 5s 32/579062 loops, longest BTC price gap 21.8s · checks with no market quote 571/18230 (book fallback used 6978) · bad close samples 74 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 145/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 145/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 329/544 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 145 tickets at every delay (right 60/145): 5s -219.49 · 10s -225.95 · 20s -211.89 · 30s -187.83. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 108, of which right 76/108. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3398 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3361 | 66.9% | 65.6% | +0.013 | -0.003 to +0.028 | $+424.32 | NO EDGE |
| Lean (bet the side BTC is on now) | 3364 | 68.1% | 67.7% | +0.004 | -0.012 to +0.019 | $+121.48 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1713 | 44.8% | 38.0% | +0.067 | +0.046 to +0.088 | $+1153.17 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 674 | 63.2% | 50.6% | +0.126 | +0.090 to +0.162 | $+851.67 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2107 -> **model is sharper**

## 3:30 left (3602 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3554 | 66.5% | 64.6% | +0.019 | +0.005 to +0.033 | $+670.22 | PASSES |
| Lean (bet the side BTC is on now) | 3560 | 72.9% | 71.9% | +0.011 | -0.003 to +0.025 | $+391.05 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2074 | 37.1% | 32.8% | +0.043 | +0.025 to +0.061 | $+900.60 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 397 | 62.0% | 51.5% | +0.105 | +0.058 to +0.151 | $+415.33 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1823 vs market 0.1857 -> **model is sharper**

## 3:00 left (3626 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3561 | 66.9% | 64.1% | +0.028 | +0.015 to +0.042 | $+1009.33 | PASSES |
| Lean (bet the side BTC is on now) | 3565 | 76.0% | 75.5% | +0.005 | -0.008 to +0.018 | $+177.89 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2302 | 31.2% | 27.9% | +0.034 | +0.018 to +0.049 | $+773.16 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 142 | 87.3% | 72.2% | +0.151 | +0.095 to +0.207 | $+214.20 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1642 vs market 0.1664 -> **model is sharper**

## 2:00 left (3622 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3340 | 60.8% | 58.9% | +0.019 | +0.007 to +0.031 | $+630.97 | PASSES |
| Lean (bet the side BTC is on now) | 3274 | 82.1% | 80.2% | +0.019 | +0.007 to +0.031 | $+622.81 | PASSES |
| Edge (model beats the ask by 3c+) | 2734 | 20.7% | 19.2% | +0.016 | +0.003 to +0.028 | $+426.91 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 91 | 90.1% | 72.9% | +0.172 | +0.109 to +0.234 | $+156.16 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1275 vs market 0.1270 -> **market is sharper**

## 1:00 left (3569 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2620 | 49.5% | 46.0% | +0.035 | +0.024 to +0.047 | $+927.49 | PASSES |
| Lean (bet the side BTC is on now) | 2140 | 86.6% | 81.4% | +0.052 | +0.038 to +0.066 | $+1117.15 | PASSES |
| Edge (model beats the ask by 3c+) | 3144 | 14.7% | 11.7% | +0.030 | +0.021 to +0.039 | $+948.29 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0807 vs market 0.0881 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3739, bias $-0.01, sd $0.27 (set BASIS_SD near 0)
- spot at open: n=3738, bias $-4.32, sd $36.65 (set BASIS_SD near 37)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4375 | 2207 | 55% | 57% |
| 60%-70% | 3917 | 2369 | 65% | 71% |
| 70%-80% | 3184 | 2132 | 75% | 82% |
| 80%-90% | 6330 | 2819 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3722 | 17637 | 0.1541 | 0.1577 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3770 (3722 with decision logging, v16+)
- Markets with a signal: 1183
- Alerts attempted: 552 · delivered: 545 · delivery failed: 7
- Simulated fills (quote available, size not verified): 145
- Expired alerts: 400 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 471 markets, would have won 320, +413.01 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 222 markets, would have won 177, +603.20 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 21 markets, would have won 14, +11.04 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 504/545 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3855 · valid comparisons: 3555
- Missing/untrusted: 74 sampling gaps (>6s hole or <20 samples), 194 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.62, typical gap $8.16, worst $359.05
- Coinbase would have named the wrong winner: 91/3555 (2.6%)
- Rounds settling within $10 of the target: 363, wrong winner 85 (23%)
- Rounds settling within $25 of the target: 917, wrong winner 91 (10%)
- Rounds settling within $50 of the target: 1629, wrong winner 91 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 544 (goal: 300)
- Simulated paper trades: 145 · no-trade (expired/unconfirmed): 399
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 60/145 = 41% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -187.83 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 552
- Coinbase trade -> we received it: median 994 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1582 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 253/544 | 291 | 0 | +237.56 |
| 10s | 235/544 | 309 | 0 | +184.79 |
| 20s | 199/544 | 345 | 0 | +17.01 |
| 30s | 145/544 | 399 | 0 | -187.83 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 351 · loops: 579062 · loops over 5s: 32 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

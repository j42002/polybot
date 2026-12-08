# polybot report

Updated 2026-12-08 10:12 UTC | 17304 checkpoints logged | 16664 graded | 3525 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3477 settled rounds observed · 524 alerts (517 delivered) · **136 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 90/3322 valid rounds (2.7%) where Coinbase points at the wrong winner · missing 280
2. **Model vs market accuracy (Brier, lower is better):** model 0.1546 vs market 0.1584 on 3477 rounds -> model sharper
3. **Simulated profit after fees:** -154.11 on 136 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.12 to +0.85
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 136 trades at the live 0.11 coefficient -165.76 · zero fee -80.38. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 237/517 · 10s 222/517 · 20s 187/517 · 30s 136/517
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 328 runs, stalls over 5s 25/541125 loops, longest BTC price gap 21.8s · checks with no market quote 527/17032 (book fallback used 6519) · bad close samples 70 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 136/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 136/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 312/516 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 136 tickets at every delay (right 57/136): 5s -187.05 · 10s -192.11 · 20s -176.81 · 30s -154.11. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 101, of which right 71/101. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3180 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3143 | 66.4% | 65.5% | +0.009 | -0.007 to +0.025 | $+296.56 | NO EDGE |
| Lean (bet the side BTC is on now) | 3146 | 67.7% | 67.7% | +0.001 | -0.015 to +0.017 | $+20.19 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1607 | 45.3% | 38.4% | +0.069 | +0.047 to +0.090 | $+1103.32 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 651 | 63.0% | 50.6% | +0.124 | +0.087 to +0.161 | $+808.12 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2044 vs market 0.2111 -> **model is sharper**

## 3:30 left (3369 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3321 | 66.3% | 64.5% | +0.018 | +0.004 to +0.033 | $+611.00 | PASSES |
| Lean (bet the side BTC is on now) | 3327 | 72.8% | 71.8% | +0.011 | -0.004 to +0.025 | $+358.65 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1946 | 37.8% | 33.0% | +0.047 | +0.029 to +0.066 | $+923.83 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 376 | 62.8% | 51.4% | +0.114 | +0.066 to +0.161 | $+426.95 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1829 vs market 0.1871 -> **model is sharper**

## 3:00 left (3392 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3328 | 67.3% | 64.2% | +0.032 | +0.018 to +0.045 | $+1055.39 | PASSES |
| Lean (bet the side BTC is on now) | 3332 | 75.7% | 75.5% | +0.002 | -0.012 to +0.016 | $+74.47 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2161 | 31.7% | 28.0% | +0.036 | +0.020 to +0.053 | $+779.02 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 135 | 87.4% | 72.1% | +0.153 | +0.096 to +0.210 | $+206.09 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1644 vs market 0.1668 -> **model is sharper**

## 2:00 left (3386 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3121 | 60.7% | 59.1% | +0.016 | +0.004 to +0.029 | $+503.75 | PASSES |
| Lean (bet the side BTC is on now) | 3058 | 82.1% | 80.3% | +0.018 | +0.005 to +0.031 | $+555.58 | PASSES |
| Edge (model beats the ask by 3c+) | 2555 | 20.7% | 19.3% | +0.014 | +0.002 to +0.027 | $+368.65 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 85 | 89.4% | 72.7% | +0.167 | +0.100 to +0.233 | $+141.71 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1279 vs market 0.1274 -> **market is sharper**

## 1:00 left (3337 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2449 | 49.4% | 46.0% | +0.033 | +0.021 to +0.045 | $+814.00 | PASSES |
| Lean (bet the side BTC is on now) | 2000 | 86.3% | 81.3% | +0.050 | +0.035 to +0.064 | $+995.35 | PASSES |
| Edge (model beats the ask by 3c+) | 2939 | 14.8% | 11.8% | +0.030 | +0.021 to +0.039 | $+881.66 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0817 vs market 0.0887 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3494, bias $-0.01, sd $0.28 (set BASIS_SD near 0)
- spot at open: n=3493, bias $-4.49, sd $37.51 (set BASIS_SD near 38)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4094 | 2069 | 55% | 57% |
| 60%-70% | 3650 | 2206 | 65% | 71% |
| 70%-80% | 2988 | 1996 | 75% | 82% |
| 80%-90% | 5921 | 2626 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3477 | 16484 | 0.1546 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3525 (3477 with decision logging, v16+)
- Markets with a signal: 1131
- Alerts attempted: 524 · delivered: 517 · delivery failed: 7
- Simulated fills (quote available, size not verified): 136
- Expired alerts: 381 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 450 markets, would have won 305, +398.32 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 216 markets, would have won 172, +586.47 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 20 markets, would have won 14, +17.95 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 476/517 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3602 · valid comparisons: 3322
- Missing/untrusted: 70 sampling gaps (>6s hole or <20 samples), 178 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.90, typical gap $8.34, worst $359.05
- Coinbase would have named the wrong winner: 90/3322 (2.7%)
- Rounds settling within $10 of the target: 345, wrong winner 84 (24%)
- Rounds settling within $25 of the target: 865, wrong winner 90 (10%)
- Rounds settling within $50 of the target: 1524, wrong winner 90 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 516 (goal: 300)
- Simulated paper trades: 136 · no-trade (expired/unconfirmed): 380
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 57/136 = 42% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -154.11 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 524
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1581 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 237/516 | 279 | 0 | +251.13 |
| 10s | 222/516 | 294 | 0 | +200.29 |
| 20s | 187/516 | 329 | 0 | +23.28 |
| 30s | 136/516 | 380 | 0 | -154.11 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 328 · loops: 541125 · loops over 5s: 25 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

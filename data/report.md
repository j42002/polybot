# polybot report

Updated 2026-11-29 01:03 UTC | 4871 checkpoints logged | 4671 graded | 986 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 938 settled rounds observed · 166 alerts (161 delivered) · **43 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 34/918 valid rounds (3.7%) where Coinbase points at the wrong winner · missing 49
2. **Model vs market accuracy (Brier, lower is better):** model 0.1598 vs market 0.1635 on 938 rounds -> model sharper
3. **Simulated profit after fees:** +34.93 on 43 trades of $10 · win rate 53% vs break-even 50%, 95% range per trade -2.57 to +4.19
4. **Quote available at simulated tap (size not verified):** 5s 59/161 · 10s 57/161 · 20s 50/161 · 30s 44/161
5. **Max drawdown:** -60.71
6. **Loop health and missing data:** 88 runs, stalls over 5s 15/145155 loops, longest BTC price gap 21.8s · checks with no market quote 104/4599 (book fallback used 1887) · bad close samples 20 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 43/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 43/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 101/160 delivered alerts (63%) vs average break-even 52% at the alert price.
- Same 43 tickets at every delay (right 23/43): 5s +34.14 · 10s +31.98 · 20s +37.07 · 30s +34.93. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 15, of which right 11/15. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (919 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 917 | 66.7% | 64.7% | +0.020 | -0.009 to +0.050 | $+187.75 | NO EDGE |
| Lean (bet the side BTC is on now) | 919 | 67.0% | 67.0% | +0.001 | -0.029 to +0.031 | $+7.23 | NO EDGE |
| Edge (model beats the ask by 3c+) | 477 | 50.9% | 42.8% | +0.081 | +0.040 to +0.122 | $+386.87 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 229 | 65.9% | 52.3% | +0.137 | +0.075 to +0.199 | $+313.00 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2077 vs market 0.2155 -> **model is sharper**

## 3:30 left (934 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 930 | 66.2% | 63.4% | +0.029 | +0.000 to +0.057 | $+265.79 | PASSES |
| Lean (bet the side BTC is on now) | 934 | 70.2% | 71.0% | -0.008 | -0.036 to +0.021 | $-72.21 | NO EDGE |
| Edge (model beats the ask by 3c+) | 537 | 38.2% | 35.5% | +0.027 | -0.010 to +0.064 | $+143.64 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 113 | 55.8% | 52.0% | +0.038 | -0.052 to +0.128 | $+42.79 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1938 vs market 0.1946 -> **model is sharper**

## 3:00 left (940 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 937 | 65.1% | 62.4% | +0.027 | +0.000 to +0.053 | $+252.20 | PASSES |
| Lean (bet the side BTC is on now) | 938 | 75.5% | 74.2% | +0.013 | -0.013 to +0.040 | $+123.95 | NO EDGE |
| Edge (model beats the ask by 3c+) | 578 | 35.3% | 31.3% | +0.040 | +0.008 to +0.073 | $+233.56 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 51 | 88.2% | 71.7% | +0.166 | +0.075 to +0.256 | $+84.43 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1695 vs market 0.1740 -> **model is sharper**

## 2:00 left (945 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 896 | 61.3% | 58.8% | +0.024 | +0.001 to +0.048 | $+217.98 | PASSES |
| Lean (bet the side BTC is on now) | 881 | 82.3% | 79.9% | +0.024 | +0.000 to +0.048 | $+212.72 | PASSES |
| Edge (model beats the ask by 3c+) | 697 | 23.2% | 21.2% | +0.020 | -0.004 to +0.045 | $+140.23 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 28 | 92.9% | 73.8% | +0.190 | +0.094 to +0.287 | $+53.23 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1286 vs market 0.1280 -> **market is sharper**

## 1:00 left (933 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 705 | 49.2% | 47.8% | +0.014 | -0.010 to +0.038 | $+97.31 | NO EDGE |
| Lean (bet the side BTC is on now) | 599 | 85.5% | 81.6% | +0.039 | +0.011 to +0.066 | $+230.91 | PASSES |
| Edge (model beats the ask by 3c+) | 827 | 15.5% | 12.2% | +0.033 | +0.014 to +0.051 | $+272.49 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0884 vs market 0.0960 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=986, bias $-0.04, sd $0.52 (set BASIS_SD near 1)
- spot at open: n=986, bias $-4.17, sd $21.14 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1150 | 587 | 55% | 57% |
| 60%-70% | 1048 | 627 | 65% | 70% |
| 70%-80% | 883 | 574 | 75% | 80% |
| 80%-90% | 1579 | 698 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 938 | 4491 | 0.1598 | 0.1635 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 986 (938 with decision logging, v16+)
- Markets with a signal: 373
- Alerts attempted: 166 · delivered: 161 · delivery failed: 5
- Simulated fills (quote available, size not verified): 44
- Expired alerts: 117 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 148 markets, would have won 98, +81.78 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 77 markets, would have won 58, +175.36 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 10 markets, would have won 7, +9.56 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 146/161 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 967 · valid comparisons: 918
- Missing/untrusted: 20 sampling gaps (>6s hole or <20 samples), 29 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-3.20, typical gap $4.12, worst $20.80
- Coinbase would have named the wrong winner: 34/918 (3.7%)
- Rounds settling within $10 of the target: 149, wrong winner 33 (22%)
- Rounds settling within $25 of the target: 360, wrong winner 34 (9%)
- Rounds settling within $50 of the target: 569, wrong winner 34 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 160 (goal: 300)
- Simulated paper trades: 43 · no-trade (expired/unconfirmed): 117
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 23/43 = 53% vs break-even 49.8% (price paid + fee)
- Paper P&L after fees: +34.93 at $10 a trade · max drawdown: -60.71

## Ticket speed (measured, not assumed)

- Tickets: 166
- Coinbase trade -> we received it: median 1027 ms (worst 6396)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 240)
- Decision -> Discord accepted: median 1547 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 58/160 | 102 | 0 | +115.25 |
| 10s | 56/160 | 104 | 0 | +85.89 |
| 20s | 49/160 | 111 | 0 | +78.30 |
| 30s | 43/160 | 117 | 0 | +34.93 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 88 · loops: 145155 · loops over 5s: 15 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

# polybot report

Updated 2026-11-30 19:30 UTC | 7272 checkpoints logged | 7006 graded | 1477 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1429 settled rounds observed · 263 alerts (258 delivered) · **88 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 56/1392 valid rounds (4.0%) where Coinbase points at the wrong winner · missing 80
2. **Model vs market accuracy (Brier, lower is better):** model 0.1584 vs market 0.1611 on 1429 rounds -> model sharper
3. **Simulated profit after fees:** -98.67 on 88 trades of $10 · win rate 43% vs break-even 46%, 95% range per trade -3.53 to +1.29
4. **Quote available at simulated tap (size not verified):** 5s 130/258 · 10s 126/258 · 20s 114/258 · 30s 88/258
5. **Max drawdown:** -146.80
6. **Loop health and missing data:** 134 runs, stalls over 5s 19/221045 loops, longest BTC price gap 21.8s · checks with no market quote 169/7000 (book fallback used 2835) · bad close samples 33 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 88/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 88/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 150/258 delivered alerts (58%) vs average break-even 51% at the alert price.
- Same 88 tickets at every delay (right 38/88): 5s -120.49 · 10s -122.50 · 20s -111.45 · 30s -98.67. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 42, of which right 26/42. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1364 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1361 | 67.5% | 65.1% | +0.024 | -0.000 to +0.049 | $+330.08 | NO EDGE |
| Lean (bet the side BTC is on now) | 1364 | 67.3% | 67.1% | +0.002 | -0.022 to +0.027 | $+30.64 | NO EDGE |
| Edge (model beats the ask by 3c+) | 747 | 49.1% | 42.3% | +0.069 | +0.036 to +0.101 | $+512.38 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 360 | 63.9% | 51.7% | +0.121 | +0.072 to +0.171 | $+437.40 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2113 -> **model is sharper**

## 3:30 left (1407 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1399 | 65.2% | 63.9% | +0.013 | -0.010 to +0.036 | $+181.63 | NO EDGE |
| Lean (bet the side BTC is on now) | 1405 | 70.7% | 71.3% | -0.005 | -0.028 to +0.018 | $-71.88 | NO EDGE |
| Edge (model beats the ask by 3c+) | 825 | 39.3% | 36.0% | +0.032 | +0.003 to +0.062 | $+267.92 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 165 | 54.5% | 51.1% | +0.034 | -0.040 to +0.109 | $+56.46 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1888 vs market 0.1901 -> **model is sharper**

## 3:00 left (1414 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1403 | 66.1% | 62.9% | +0.032 | +0.010 to +0.053 | $+446.64 | PASSES |
| Lean (bet the side BTC is on now) | 1405 | 74.9% | 74.4% | +0.005 | -0.017 to +0.026 | $+68.04 | NO EDGE |
| Edge (model beats the ask by 3c+) | 903 | 34.6% | 31.3% | +0.033 | +0.007 to +0.059 | $+297.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 83 | 85.5% | 71.9% | +0.136 | +0.060 to +0.213 | $+113.15 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1681 vs market 0.1706 -> **model is sharper**

## 2:00 left (1421 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1335 | 60.4% | 58.5% | +0.020 | +0.000 to +0.039 | $+262.47 | PASSES |
| Lean (bet the side BTC is on now) | 1305 | 81.7% | 79.8% | +0.019 | -0.000 to +0.039 | $+252.50 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1056 | 22.7% | 21.0% | +0.017 | -0.003 to +0.037 | $+183.73 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 42 | 85.7% | 73.3% | +0.124 | +0.018 to +0.230 | $+52.03 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1301 vs market 0.1295 -> **market is sharper**

## 1:00 left (1400 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1050 | 49.0% | 46.9% | +0.020 | +0.001 to +0.039 | $+212.33 | PASSES |
| Lean (bet the side BTC is on now) | 871 | 84.6% | 81.2% | +0.034 | +0.011 to +0.057 | $+298.69 | PASSES |
| Edge (model beats the ask by 3c+) | 1243 | 14.0% | 11.5% | +0.025 | +0.010 to +0.039 | $+308.33 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0893 vs market 0.0934 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1477, bias $-0.03, sd $0.42 (set BASIS_SD near 0)
- spot at open: n=1476, bias $-6.43, sd $22.28 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1683 | 852 | 55% | 56% |
| 60%-70% | 1534 | 912 | 65% | 69% |
| 70%-80% | 1290 | 852 | 75% | 80% |
| 80%-90% | 2488 | 1070 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1429 | 6826 | 0.1584 | 0.1611 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1477 (1429 with decision logging, v16+)
- Markets with a signal: 574
- Alerts attempted: 263 · delivered: 258 · delivery failed: 5
- Simulated fills (quote available, size not verified): 88
- Expired alerts: 170 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 226 markets, would have won 149, +127.80 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 120 markets, would have won 91, +278.02 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 14 markets, would have won 11, +24.76 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 231/258 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1472 · valid comparisons: 1392
- Missing/untrusted: 33 sampling gaps (>6s hole or <20 samples), 47 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.44, typical gap $5.28, worst $23.86
- Coinbase would have named the wrong winner: 56/1392 (4.0%)
- Rounds settling within $10 of the target: 199, wrong winner 52 (26%)
- Rounds settling within $25 of the target: 504, wrong winner 56 (11%)
- Rounds settling within $50 of the target: 839, wrong winner 56 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 258 (goal: 300)
- Simulated paper trades: 88 · no-trade (expired/unconfirmed): 170
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 38/88 = 43% vs break-even 46.2% (price paid + fee)
- Paper P&L after fees: -98.67 at $10 a trade · max drawdown: -146.80

## Ticket speed (measured, not assumed)

- Tickets: 263
- Coinbase trade -> we received it: median 1040 ms (worst 9865)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 240)
- Decision -> Discord accepted: median 1546 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 130/258 | 128 | 0 | -34.14 |
| 10s | 126/258 | 132 | 0 | -61.19 |
| 20s | 114/258 | 144 | 0 | -51.39 |
| 30s | 88/258 | 170 | 0 | -98.67 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 134 · loops: 221045 · loops over 5s: 19 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

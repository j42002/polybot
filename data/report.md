# polybot report

Updated 2026-11-30 17:40 UTC | 7172 checkpoints logged | 6909 graded | 1457 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1409 settled rounds observed · 259 alerts (254 delivered) · **88 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 56/1373 valid rounds (4.1%) where Coinbase points at the wrong winner · missing 77
2. **Model vs market accuracy (Brier, lower is better):** model 0.1576 vs market 0.1600 on 1409 rounds -> model sharper
3. **Simulated profit after fees:** -98.67 on 88 trades of $10 · win rate 43% vs break-even 46%, 95% range per trade -3.53 to +1.29
4. **Quote available at simulated tap (size not verified):** 5s 128/254 · 10s 124/254 · 20s 112/254 · 30s 88/254
5. **Max drawdown:** -146.80
6. **Loop health and missing data:** 132 runs, stalls over 5s 19/217746 loops, longest BTC price gap 21.8s · checks with no market quote 167/6900 (book fallback used 2792) · bad close samples 33 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 88/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 88/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 147/254 delivered alerts (58%) vs average break-even 51% at the alert price.
- Same 88 tickets at every delay (right 38/88): 5s -120.49 · 10s -122.50 · 20s -111.45 · 30s -98.67. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 40, of which right 25/40. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1347 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1344 | 67.8% | 65.1% | +0.027 | +0.002 to +0.051 | $+358.15 | PASSES |
| Lean (bet the side BTC is on now) | 1347 | 67.5% | 67.1% | +0.004 | -0.021 to +0.028 | $+49.21 | NO EDGE |
| Edge (model beats the ask by 3c+) | 738 | 49.2% | 42.3% | +0.069 | +0.037 to +0.101 | $+510.26 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 357 | 63.9% | 51.8% | +0.121 | +0.071 to +0.171 | $+431.30 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2035 vs market 0.2103 -> **model is sharper**

## 3:30 left (1387 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1379 | 65.3% | 63.9% | +0.013 | -0.010 to +0.036 | $+183.99 | NO EDGE |
| Lean (bet the side BTC is on now) | 1385 | 70.9% | 71.3% | -0.004 | -0.027 to +0.019 | $-59.14 | NO EDGE |
| Edge (model beats the ask by 3c+) | 815 | 39.0% | 36.1% | +0.030 | -0.000 to +0.059 | $+240.69 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 162 | 53.7% | 51.2% | +0.025 | -0.050 to +0.100 | $+40.96 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1880 vs market 0.1889 -> **model is sharper**

## 3:00 left (1394 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1383 | 66.0% | 62.8% | +0.032 | +0.010 to +0.053 | $+441.67 | PASSES |
| Lean (bet the side BTC is on now) | 1385 | 75.2% | 74.5% | +0.007 | -0.015 to +0.029 | $+95.16 | NO EDGE |
| Edge (model beats the ask by 3c+) | 893 | 34.5% | 31.2% | +0.033 | +0.007 to +0.059 | $+296.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 81 | 85.2% | 72.1% | +0.131 | +0.053 to +0.209 | $+106.09 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1671 vs market 0.1696 -> **model is sharper**

## 2:00 left (1401 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1316 | 60.3% | 58.5% | +0.018 | -0.001 to +0.038 | $+242.60 | NO EDGE |
| Lean (bet the side BTC is on now) | 1287 | 82.0% | 79.8% | +0.022 | +0.002 to +0.041 | $+278.88 | PASSES |
| Edge (model beats the ask by 3c+) | 1045 | 22.6% | 20.9% | +0.017 | -0.003 to +0.037 | $+175.80 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 42 | 85.7% | 73.3% | +0.124 | +0.018 to +0.230 | $+52.03 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1291 vs market 0.1282 -> **market is sharper**

## 1:00 left (1380 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1036 | 48.6% | 46.9% | +0.017 | -0.002 to +0.036 | $+175.27 | NO EDGE |
| Lean (bet the side BTC is on now) | 859 | 84.9% | 81.3% | +0.036 | +0.013 to +0.059 | $+306.60 | PASSES |
| Edge (model beats the ask by 3c+) | 1226 | 13.9% | 11.5% | +0.025 | +0.010 to +0.039 | $+302.57 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0887 vs market 0.0925 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1457, bias $-0.03, sd $0.43 (set BASIS_SD near 0)
- spot at open: n=1456, bias $-6.34, sd $22.30 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1659 | 839 | 55% | 56% |
| 60%-70% | 1499 | 897 | 65% | 69% |
| 70%-80% | 1279 | 843 | 75% | 80% |
| 80%-90% | 2461 | 1057 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1409 | 6729 | 0.1576 | 0.16 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1457 (1409 with decision logging, v16+)
- Markets with a signal: 568
- Alerts attempted: 259 · delivered: 254 · delivery failed: 5
- Simulated fills (quote available, size not verified): 88
- Expired alerts: 166 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 225 markets, would have won 148, +122.43 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 118 markets, would have won 89, +268.88 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 14 markets, would have won 11, +24.76 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 228/254 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1450 · valid comparisons: 1373
- Missing/untrusted: 33 sampling gaps (>6s hole or <20 samples), 44 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.42, typical gap $5.30, worst $23.86
- Coinbase would have named the wrong winner: 56/1373 (4.1%)
- Rounds settling within $10 of the target: 197, wrong winner 52 (26%)
- Rounds settling within $25 of the target: 498, wrong winner 56 (11%)
- Rounds settling within $50 of the target: 830, wrong winner 56 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 254 (goal: 300)
- Simulated paper trades: 88 · no-trade (expired/unconfirmed): 166
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 38/88 = 43% vs break-even 46.2% (price paid + fee)
- Paper P&L after fees: -98.67 at $10 a trade · max drawdown: -146.80

## Ticket speed (measured, not assumed)

- Tickets: 259
- Coinbase trade -> we received it: median 1040 ms (worst 9865)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 240)
- Decision -> Discord accepted: median 1546 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 128/254 | 126 | 0 | -34.82 |
| 10s | 124/254 | 130 | 0 | -61.87 |
| 20s | 112/254 | 142 | 0 | -52.07 |
| 30s | 88/254 | 166 | 0 | -98.67 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 132 · loops: 217746 · loops over 5s: 19 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

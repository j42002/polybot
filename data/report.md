# polybot report

Updated 2026-11-30 14:54 UTC | 7018 checkpoints logged | 6758 graded | 1426 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1378 settled rounds observed · 252 alerts (247 delivered) · **86 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 56/1345 valid rounds (4.2%) where Coinbase points at the wrong winner · missing 73
2. **Model vs market accuracy (Brier, lower is better):** model 0.1577 vs market 0.1601 on 1378 rounds -> model sharper
3. **Simulated profit after fees:** -77.47 on 86 trades of $10 · win rate 44% vs break-even 46%, 95% range per trade -3.35 to +1.54
4. **Quote available at simulated tap (size not verified):** 5s 123/247 · 10s 120/247 · 20s 109/247 · 30s 86/247
5. **Max drawdown:** -140.03
6. **Loop health and missing data:** 129 runs, stalls over 5s 19/212796 loops, longest BTC price gap 21.8s · checks with no market quote 163/6746 (book fallback used 2738) · bad close samples 31 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 86/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 86/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 145/247 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 86 tickets at every delay (right 38/86): 5s -99.28 · 10s -101.29 · 20s -90.17 · 30s -77.47. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 37, of which right 24/37. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1320 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1317 | 68.0% | 65.1% | +0.029 | +0.004 to +0.053 | $+377.67 | PASSES |
| Lean (bet the side BTC is on now) | 1320 | 67.4% | 67.1% | +0.003 | -0.021 to +0.028 | $+46.11 | NO EDGE |
| Edge (model beats the ask by 3c+) | 722 | 49.9% | 42.6% | +0.073 | +0.040 to +0.106 | $+527.27 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 353 | 64.3% | 51.8% | +0.125 | +0.075 to +0.175 | $+440.23 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2033 vs market 0.2107 -> **model is sharper**

## 3:30 left (1356 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1348 | 65.1% | 63.9% | +0.012 | -0.011 to +0.035 | $+165.62 | NO EDGE |
| Lean (bet the side BTC is on now) | 1354 | 71.0% | 71.3% | -0.003 | -0.026 to +0.020 | $-43.74 | NO EDGE |
| Edge (model beats the ask by 3c+) | 796 | 39.1% | 36.1% | +0.030 | +0.000 to +0.060 | $+239.83 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 157 | 54.1% | 51.2% | +0.030 | -0.047 to +0.106 | $+46.59 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1880 vs market 0.1889 -> **model is sharper**

## 3:00 left (1363 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1352 | 65.9% | 62.7% | +0.032 | +0.010 to +0.053 | $+427.16 | PASSES |
| Lean (bet the side BTC is on now) | 1354 | 75.0% | 74.4% | +0.005 | -0.017 to +0.027 | $+70.10 | NO EDGE |
| Edge (model beats the ask by 3c+) | 873 | 34.7% | 31.3% | +0.034 | +0.008 to +0.061 | $+297.01 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 80 | 85.0% | 72.0% | +0.130 | +0.051 to +0.209 | $+104.24 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1675 vs market 0.1701 -> **model is sharper**

## 2:00 left (1370 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1288 | 60.1% | 58.2% | +0.019 | -0.001 to +0.038 | $+243.24 | NO EDGE |
| Lean (bet the side BTC is on now) | 1259 | 82.0% | 79.8% | +0.022 | +0.002 to +0.042 | $+271.60 | PASSES |
| Edge (model beats the ask by 3c+) | 1020 | 22.6% | 21.0% | +0.016 | -0.004 to +0.037 | $+167.86 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 42 | 85.7% | 73.3% | +0.124 | +0.018 to +0.230 | $+52.03 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1297 vs market 0.1282 -> **market is sharper**

## 1:00 left (1349 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1016 | 48.7% | 47.2% | +0.016 | -0.004 to +0.035 | $+159.21 | NO EDGE |
| Lean (bet the side BTC is on now) | 845 | 84.9% | 81.3% | +0.036 | +0.013 to +0.059 | $+304.23 | PASSES |
| Edge (model beats the ask by 3c+) | 1195 | 14.0% | 11.5% | +0.025 | +0.010 to +0.040 | $+295.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0886 vs market 0.0922 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1426, bias $-0.03, sd $0.43 (set BASIS_SD near 0)
- spot at open: n=1425, bias $-6.32, sd $21.36 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1627 | 821 | 55% | 56% |
| 60%-70% | 1466 | 877 | 65% | 69% |
| 70%-80% | 1250 | 822 | 75% | 80% |
| 80%-90% | 2404 | 1030 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1378 | 6578 | 0.1577 | 0.1601 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1426 (1378 with decision logging, v16+)
- Markets with a signal: 558
- Alerts attempted: 252 · delivered: 247 · delivery failed: 5
- Simulated fills (quote available, size not verified): 86
- Expired alerts: 161 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 223 markets, would have won 147, +125.52 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 117 markets, would have won 88, +265.01 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 14 markets, would have won 11, +24.76 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 221/247 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1418 · valid comparisons: 1345
- Missing/untrusted: 31 sampling gaps (>6s hole or <20 samples), 42 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.36, typical gap $5.32, worst $23.86
- Coinbase would have named the wrong winner: 56/1345 (4.2%)
- Rounds settling within $10 of the target: 195, wrong winner 52 (27%)
- Rounds settling within $25 of the target: 494, wrong winner 56 (11%)
- Rounds settling within $50 of the target: 821, wrong winner 56 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 247 (goal: 300)
- Simulated paper trades: 86 · no-trade (expired/unconfirmed): 161
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 38/86 = 44% vs break-even 46.4% (price paid + fee)
- Paper P&L after fees: -77.47 at $10 a trade · max drawdown: -140.03

## Ticket speed (measured, not assumed)

- Tickets: 252
- Coinbase trade -> we received it: median 1044 ms (worst 9865)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 240)
- Decision -> Discord accepted: median 1546 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 123/247 | 124 | 0 | -1.63 |
| 10s | 120/247 | 127 | 0 | -39.26 |
| 20s | 109/247 | 138 | 0 | -20.25 |
| 30s | 86/247 | 161 | 0 | -77.47 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 129 · loops: 212796 · loops over 5s: 19 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

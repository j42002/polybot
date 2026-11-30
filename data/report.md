# polybot report

Updated 2026-11-30 00:08 UTC | 6178 checkpoints logged | 5955 graded | 1253 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1205 settled rounds observed · 217 alerts (212 delivered) · **69 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 48/1177 valid rounds (4.1%) where Coinbase points at the wrong winner · missing 65
2. **Model vs market accuracy (Brier, lower is better):** model 0.1592 vs market 0.1619 on 1205 rounds -> model sharper
3. **Simulated profit after fees:** -10.19 on 69 trades of $10 · win rate 46% vs break-even 47%, 95% range per trade -2.96 to +2.67
4. **Quote available at simulated tap (size not verified):** 5s 97/212 · 10s 95/212 · 20s 86/212 · 30s 69/212
5. **Max drawdown:** -75.85
6. **Loop health and missing data:** 113 runs, stalls over 5s 19/186397 loops, longest BTC price gap 21.8s · checks with no market quote 127/5906 (book fallback used 2377) · bad close samples 27 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 69/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 69/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 125/212 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 69 tickets at every delay (right 32/69): 5s -38.88 · 10s -40.93 · 20s -29.81 · 30s -10.19. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 28, of which right 19/28. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1170 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1167 | 67.6% | 64.9% | +0.027 | +0.001 to +0.053 | $+313.33 | PASSES |
| Lean (bet the side BTC is on now) | 1170 | 67.1% | 67.0% | +0.001 | -0.025 to +0.027 | $+13.66 | NO EDGE |
| Edge (model beats the ask by 3c+) | 623 | 49.6% | 42.4% | +0.072 | +0.037 to +0.107 | $+448.82 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 307 | 63.5% | 51.3% | +0.122 | +0.068 to +0.176 | $+374.08 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2054 vs market 0.2117 -> **model is sharper**

## 3:30 left (1194 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1187 | 65.2% | 63.6% | +0.016 | -0.009 to +0.041 | $+191.39 | NO EDGE |
| Lean (bet the side BTC is on now) | 1192 | 70.7% | 71.2% | -0.005 | -0.029 to +0.020 | $-53.66 | NO EDGE |
| Edge (model beats the ask by 3c+) | 692 | 38.9% | 36.1% | +0.028 | -0.004 to +0.060 | $+193.89 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 141 | 54.6% | 51.5% | +0.031 | -0.050 to +0.112 | $+43.61 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1898 vs market 0.1912 -> **model is sharper**

## 3:00 left (1201 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1194 | 65.4% | 62.8% | +0.026 | +0.002 to +0.049 | $+307.47 | PASSES |
| Lean (bet the side BTC is on now) | 1195 | 75.0% | 74.5% | +0.005 | -0.018 to +0.029 | $+62.82 | NO EDGE |
| Edge (model beats the ask by 3c+) | 757 | 34.5% | 31.0% | +0.035 | +0.007 to +0.064 | $+266.29 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 67 | 83.6% | 71.8% | +0.118 | +0.028 to +0.207 | $+78.85 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1686 vs market 0.1717 -> **model is sharper**

## 2:00 left (1203 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1137 | 60.3% | 58.4% | +0.020 | -0.001 to +0.041 | $+222.49 | NO EDGE |
| Lean (bet the side BTC is on now) | 1114 | 81.6% | 79.9% | +0.017 | -0.004 to +0.039 | $+193.54 | NO EDGE |
| Edge (model beats the ask by 3c+) | 891 | 22.4% | 20.8% | +0.016 | -0.006 to +0.038 | $+146.40 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 34 | 85.3% | 73.8% | +0.115 | -0.002 to +0.232 | $+39.10 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1310 vs market 0.1296 -> **market is sharper**

## 1:00 left (1187 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 899 | 48.5% | 47.1% | +0.014 | -0.006 to +0.035 | $+129.38 | NO EDGE |
| Lean (bet the side BTC is on now) | 752 | 84.6% | 81.1% | +0.035 | +0.010 to +0.060 | $+263.85 | PASSES |
| Edge (model beats the ask by 3c+) | 1046 | 14.5% | 11.7% | +0.028 | +0.012 to +0.045 | $+296.78 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0901 vs market 0.0955 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1253, bias $-0.03, sd $0.46 (set BASIS_SD near 0)
- spot at open: n=1252, bias $-5.29, sd $21.12 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1455 | 730 | 55% | 56% |
| 60%-70% | 1311 | 783 | 65% | 69% |
| 70%-80% | 1091 | 717 | 75% | 79% |
| 80%-90% | 2087 | 895 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1205 | 5775 | 0.1592 | 0.1619 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1253 (1205 with decision logging, v16+)
- Markets with a signal: 484
- Alerts attempted: 217 · delivered: 212 · delivery failed: 5
- Simulated fills (quote available, size not verified): 69
- Expired alerts: 143 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 192 markets, would have won 124, +89.92 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 104 markets, would have won 76, +219.46 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 12 markets, would have won 9, +17.02 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 192/212 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1242 · valid comparisons: 1177
- Missing/untrusted: 27 sampling gaps (>6s hole or <20 samples), 38 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.52, typical gap $4.95, worst $23.86
- Coinbase would have named the wrong winner: 48/1177 (4.1%)
- Rounds settling within $10 of the target: 183, wrong winner 47 (26%)
- Rounds settling within $25 of the target: 453, wrong winner 48 (11%)
- Rounds settling within $50 of the target: 733, wrong winner 48 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 212 (goal: 300)
- Simulated paper trades: 69 · no-trade (expired/unconfirmed): 143
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 32/69 = 46% vs break-even 47.5% (price paid + fee)
- Paper P&L after fees: -10.19 at $10 a trade · max drawdown: -75.85

## Ticket speed (measured, not assumed)

- Tickets: 217
- Coinbase trade -> we received it: median 1011 ms (worst 9865)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 240)
- Decision -> Discord accepted: median 1546 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 97/212 | 115 | 0 | +63.74 |
| 10s | 95/212 | 117 | 0 | +34.49 |
| 20s | 86/212 | 126 | 0 | +53.92 |
| 30s | 69/212 | 143 | 0 | -10.19 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 113 · loops: 186397 · loops over 5s: 19 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

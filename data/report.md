# polybot report

Updated 2026-11-29 21:21 UTC | 6019 checkpoints logged | 5800 graded | 1219 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1171 settled rounds observed · 210 alerts (205 delivered) · **67 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 46/1143 valid rounds (4.0%) where Coinbase points at the wrong winner · missing 66
2. **Model vs market accuracy (Brier, lower is better):** model 0.1596 vs market 0.1619 on 1171 rounds -> model sharper
3. **Simulated profit after fees:** -6.67 on 67 trades of $10 · win rate 46% vs break-even 48%, 95% range per trade -2.97 to +2.77
4. **Quote available at simulated tap (size not verified):** 5s 94/205 · 10s 92/205 · 20s 84/205 · 30s 67/205
5. **Max drawdown:** -75.85
6. **Loop health and missing data:** 110 runs, stalls over 5s 19/181447 loops, longest BTC price gap 21.8s · checks with no market quote 123/5747 (book fallback used 2315) · bad close samples 27 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 67/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 67/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 122/205 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 67 tickets at every delay (right 31/67): 5s -35.43 · 10s -37.48 · 20s -26.36 · 30s -6.67. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 27, of which right 19/27. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1139 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1136 | 67.7% | 65.0% | +0.027 | +0.000 to +0.054 | $+305.94 | PASSES |
| Lean (bet the side BTC is on now) | 1139 | 67.5% | 67.0% | +0.005 | -0.022 to +0.032 | $+57.66 | NO EDGE |
| Edge (model beats the ask by 3c+) | 601 | 49.8% | 42.7% | +0.071 | +0.035 to +0.107 | $+424.81 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 296 | 63.5% | 51.4% | +0.121 | +0.066 to +0.176 | $+357.33 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2055 vs market 0.2116 -> **model is sharper**

## 3:30 left (1163 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1156 | 65.4% | 63.6% | +0.018 | -0.007 to +0.043 | $+208.12 | NO EDGE |
| Lean (bet the side BTC is on now) | 1161 | 70.8% | 71.2% | -0.004 | -0.029 to +0.021 | $-45.06 | NO EDGE |
| Edge (model beats the ask by 3c+) | 673 | 38.5% | 36.0% | +0.025 | -0.008 to +0.057 | $+165.60 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 136 | 55.1% | 51.6% | +0.035 | -0.047 to +0.118 | $+47.77 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1901 vs market 0.1906 -> **model is sharper**

## 3:00 left (1170 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1163 | 65.4% | 63.0% | +0.025 | +0.001 to +0.048 | $+287.95 | PASSES |
| Lean (bet the side BTC is on now) | 1164 | 75.0% | 74.5% | +0.005 | -0.018 to +0.029 | $+62.15 | NO EDGE |
| Edge (model beats the ask by 3c+) | 735 | 34.3% | 31.0% | +0.033 | +0.004 to +0.062 | $+243.60 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 65 | 83.1% | 71.6% | +0.114 | +0.022 to +0.207 | $+74.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1691 vs market 0.1718 -> **model is sharper**

## 2:00 left (1172 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1110 | 60.0% | 58.3% | +0.017 | -0.004 to +0.039 | $+193.18 | NO EDGE |
| Lean (bet the side BTC is on now) | 1088 | 81.5% | 80.0% | +0.016 | -0.006 to +0.037 | $+170.08 | NO EDGE |
| Edge (model beats the ask by 3c+) | 872 | 22.6% | 20.9% | +0.017 | -0.005 to +0.040 | $+150.22 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 34 | 85.3% | 73.8% | +0.115 | -0.002 to +0.232 | $+39.10 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1315 vs market 0.1302 -> **market is sharper**

## 1:00 left (1156 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 871 | 48.9% | 47.3% | +0.016 | -0.005 to +0.037 | $+138.82 | NO EDGE |
| Lean (bet the side BTC is on now) | 732 | 84.4% | 81.1% | +0.033 | +0.008 to +0.058 | $+240.55 | PASSES |
| Edge (model beats the ask by 3c+) | 1018 | 14.4% | 11.6% | +0.029 | +0.012 to +0.045 | $+290.81 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0901 vs market 0.0953 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1219, bias $-0.03, sd $0.47 (set BASIS_SD near 0)
- spot at open: n=1218, bias $-5.29, sd $20.73 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1411 | 711 | 55% | 56% |
| 60%-70% | 1282 | 763 | 65% | 69% |
| 70%-80% | 1070 | 700 | 75% | 79% |
| 80%-90% | 2026 | 872 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1171 | 5620 | 0.1596 | 0.1619 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1219 (1171 with decision logging, v16+)
- Markets with a signal: 467
- Alerts attempted: 210 · delivered: 205 · delivery failed: 5
- Simulated fills (quote available, size not verified): 67
- Expired alerts: 138 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 185 markets, would have won 119, +78.61 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 100 markets, would have won 73, +208.38 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 12 markets, would have won 9, +17.02 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 186/205 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1209 · valid comparisons: 1143
- Missing/untrusted: 27 sampling gaps (>6s hole or <20 samples), 39 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.23, typical gap $4.61, worst $21.03
- Coinbase would have named the wrong winner: 46/1143 (4.0%)
- Rounds settling within $10 of the target: 180, wrong winner 45 (25%)
- Rounds settling within $25 of the target: 445, wrong winner 46 (10%)
- Rounds settling within $50 of the target: 720, wrong winner 46 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 205 (goal: 300)
- Simulated paper trades: 67 · no-trade (expired/unconfirmed): 138
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 31/67 = 46% vs break-even 47.5% (price paid + fee)
- Paper P&L after fees: -6.67 at $10 a trade · max drawdown: -75.85

## Ticket speed (measured, not assumed)

- Tickets: 210
- Coinbase trade -> we received it: median 994 ms (worst 9865)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 240)
- Decision -> Discord accepted: median 1546 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 94/205 | 111 | 0 | +77.66 |
| 10s | 92/205 | 113 | 0 | +48.41 |
| 20s | 84/205 | 121 | 0 | +57.37 |
| 30s | 67/205 | 138 | 0 | -6.67 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 110 · loops: 181447 · loops over 5s: 19 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

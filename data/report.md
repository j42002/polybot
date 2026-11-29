# polybot report

Updated 2026-11-29 09:22 UTC | 5338 checkpoints logged | 5130 graded | 1080 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1032 settled rounds observed · 189 alerts (184 delivered) · **57 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 40/1007 valid rounds (4.0%) where Coinbase points at the wrong winner · missing 59
2. **Model vs market accuracy (Brier, lower is better):** model 0.1585 vs market 0.1614 on 1032 rounds -> model sharper
3. **Simulated profit after fees:** +6.31 on 57 trades of $10 · win rate 47% vs break-even 48%, 95% range per trade -3.01 to +3.24
4. **Quote available at simulated tap (size not verified):** 5s 79/184 · 10s 77/184 · 20s 70/184 · 30s 57/184
5. **Max drawdown:** -74.45
6. **Loop health and missing data:** 97 runs, stalls over 5s 18/159999 loops, longest BTC price gap 21.8s · checks with no market quote 110/5066 (book fallback used 2058) · bad close samples 24 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 57/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 57/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 112/183 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 57 tickets at every delay (right 27/57): 5s -24.84 · 10s -27.00 · 20s -14.53 · 30s +6.31. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 21, of which right 16/21. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1008 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1005 | 67.5% | 64.9% | +0.025 | -0.003 to +0.054 | $+252.68 | NO EDGE |
| Lean (bet the side BTC is on now) | 1008 | 67.7% | 67.0% | +0.007 | -0.022 to +0.035 | $+66.67 | NO EDGE |
| Edge (model beats the ask by 3c+) | 535 | 51.2% | 43.1% | +0.081 | +0.043 to +0.120 | $+434.06 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 259 | 65.3% | 52.1% | +0.131 | +0.073 to +0.190 | $+340.17 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2058 vs market 0.2137 -> **model is sharper**

## 3:30 left (1027 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1022 | 66.5% | 63.6% | +0.029 | +0.003 to +0.056 | $+298.62 | PASSES |
| Lean (bet the side BTC is on now) | 1027 | 71.0% | 71.1% | -0.002 | -0.028 to +0.025 | $-16.97 | NO EDGE |
| Edge (model beats the ask by 3c+) | 593 | 38.3% | 35.9% | +0.024 | -0.011 to +0.059 | $+140.22 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 125 | 55.2% | 51.8% | +0.034 | -0.052 to +0.119 | $+42.23 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1907 vs market 0.1909 -> **model is sharper**

## 3:00 left (1033 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1030 | 65.2% | 62.7% | +0.026 | +0.001 to +0.051 | $+266.11 | PASSES |
| Lean (bet the side BTC is on now) | 1031 | 75.5% | 74.3% | +0.012 | -0.014 to +0.037 | $+120.15 | NO EDGE |
| Edge (model beats the ask by 3c+) | 648 | 34.6% | 31.5% | +0.031 | -0.000 to +0.062 | $+199.47 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 59 | 83.1% | 71.9% | +0.112 | +0.015 to +0.208 | $+65.83 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1691 vs market 0.1713 -> **model is sharper**

## 2:00 left (1038 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 984 | 61.2% | 58.7% | +0.025 | +0.002 to +0.047 | $+242.48 | PASSES |
| Lean (bet the side BTC is on now) | 967 | 82.3% | 80.0% | +0.023 | +0.000 to +0.045 | $+219.35 | PASSES |
| Edge (model beats the ask by 3c+) | 772 | 22.9% | 20.9% | +0.020 | -0.003 to +0.044 | $+157.15 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 30 | 90.0% | 73.9% | +0.161 | +0.052 to +0.270 | $+48.35 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1277 vs market 0.1269 -> **market is sharper**

## 1:00 left (1024 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 775 | 48.4% | 47.3% | +0.011 | -0.011 to +0.034 | $+86.29 | NO EDGE |
| Lean (bet the side BTC is on now) | 651 | 85.1% | 81.1% | +0.040 | +0.014 to +0.067 | $+260.84 | PASSES |
| Edge (model beats the ask by 3c+) | 905 | 15.0% | 11.9% | +0.032 | +0.014 to +0.049 | $+286.33 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0884 vs market 0.0954 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1080, bias $-0.03, sd $0.50 (set BASIS_SD near 0)
- spot at open: n=1079, bias $-4.82, sd $20.53 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1248 | 631 | 55% | 57% |
| 60%-70% | 1136 | 679 | 65% | 70% |
| 70%-80% | 962 | 625 | 75% | 79% |
| 80%-90% | 1773 | 768 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1032 | 4950 | 0.1585 | 0.1614 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1080 (1032 with decision logging, v16+)
- Markets with a signal: 418
- Alerts attempted: 189 · delivered: 184 · delivery failed: 5
- Simulated fills (quote available, size not verified): 57
- Expired alerts: 127 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 164 markets, would have won 107, +69.09 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 89 markets, would have won 66, +191.27 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 11 markets, would have won 8, +14.02 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 168/184 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1066 · valid comparisons: 1007
- Missing/untrusted: 24 sampling gaps (>6s hole or <20 samples), 35 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-3.80, typical gap $4.54, worst $21.03
- Coinbase would have named the wrong winner: 40/1007 (4.0%)
- Rounds settling within $10 of the target: 165, wrong winner 39 (24%)
- Rounds settling within $25 of the target: 400, wrong winner 40 (10%)
- Rounds settling within $50 of the target: 643, wrong winner 40 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 183 (goal: 300)
- Simulated paper trades: 57 · no-trade (expired/unconfirmed): 126
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 27/57 = 47% vs break-even 47.8% (price paid + fee)
- Paper P&L after fees: +6.31 at $10 a trade · max drawdown: -74.45

## Ticket speed (measured, not assumed)

- Tickets: 189
- Coinbase trade -> we received it: median 1011 ms (worst 9137)
- Coinbase request round trip: median 14 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 240)
- Decision -> Discord accepted: median 1547 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 78/183 | 105 | 0 | +89.16 |
| 10s | 76/183 | 107 | 0 | +59.80 |
| 20s | 69/183 | 114 | 0 | +59.59 |
| 30s | 57/183 | 126 | 0 | +6.31 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 97 · loops: 159999 · loops over 5s: 18 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

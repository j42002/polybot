# polybot report

Updated 2026-11-29 16:44 UTC | 5767 checkpoints logged | 5554 graded | 1168 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1120 settled rounds observed · 202 alerts (197 delivered) · **63 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 42/1094 valid rounds (3.8%) where Coinbase points at the wrong winner · missing 60
2. **Model vs market accuracy (Brier, lower is better):** model 0.1588 vs market 0.1609 on 1120 rounds -> model sharper
3. **Simulated profit after fees:** -17.36 on 63 trades of $10 · win rate 46% vs break-even 47%, 95% range per trade -3.22 to +2.66
4. **Quote available at simulated tap (size not verified):** 5s 87/197 · 10s 85/197 · 20s 78/197 · 30s 63/197
5. **Max drawdown:** -74.45
6. **Loop health and missing data:** 105 runs, stalls over 5s 19/173197 loops, longest BTC price gap 21.8s · checks with no market quote 116/5495 (book fallback used 2222) · bad close samples 26 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 63/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 63/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 118/197 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 63 tickets at every delay (right 29/63): 5s -47.36 · 10s -49.52 · 20s -37.05 · 30s -17.36. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 24, of which right 18/24. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1093 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1090 | 67.7% | 65.0% | +0.027 | -0.000 to +0.054 | $+295.12 | NO EDGE |
| Lean (bet the side BTC is on now) | 1093 | 67.8% | 67.0% | +0.008 | -0.019 to +0.035 | $+89.72 | NO EDGE |
| Edge (model beats the ask by 3c+) | 581 | 50.1% | 42.8% | +0.073 | +0.036 to +0.109 | $+422.69 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 284 | 63.7% | 51.6% | +0.121 | +0.065 to +0.177 | $+344.14 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2059 vs market 0.2125 -> **model is sharper**

## 3:30 left (1113 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1107 | 65.9% | 63.4% | +0.025 | -0.001 to +0.050 | $+271.34 | NO EDGE |
| Lean (bet the side BTC is on now) | 1112 | 71.1% | 71.1% | +0.000 | -0.026 to +0.026 | $+1.04 | NO EDGE |
| Edge (model beats the ask by 3c+) | 639 | 38.7% | 36.0% | +0.026 | -0.008 to +0.060 | $+167.03 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 131 | 55.7% | 51.6% | +0.041 | -0.043 to +0.125 | $+53.85 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1899 vs market 0.1905 -> **model is sharper**

## 3:00 left (1120 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1115 | 65.6% | 62.9% | +0.027 | +0.003 to +0.051 | $+296.87 | PASSES |
| Lean (bet the side BTC is on now) | 1116 | 75.3% | 74.4% | +0.009 | -0.015 to +0.033 | $+100.41 | NO EDGE |
| Edge (model beats the ask by 3c+) | 703 | 34.0% | 31.1% | +0.028 | -0.001 to +0.058 | $+200.29 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 64 | 82.8% | 71.8% | +0.110 | +0.017 to +0.204 | $+70.53 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1687 vs market 0.1703 -> **model is sharper**

## 2:00 left (1122 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1065 | 60.6% | 58.7% | +0.019 | -0.003 to +0.040 | $+198.59 | NO EDGE |
| Lean (bet the side BTC is on now) | 1045 | 82.0% | 80.0% | +0.020 | -0.002 to +0.042 | $+208.66 | NO EDGE |
| Edge (model beats the ask by 3c+) | 834 | 22.7% | 20.8% | +0.019 | -0.004 to +0.041 | $+155.48 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 32 | 90.6% | 74.2% | +0.164 | +0.062 to +0.266 | $+52.43 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1291 vs market 0.1280 -> **market is sharper**

## 1:00 left (1106 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 836 | 48.6% | 47.5% | +0.011 | -0.010 to +0.032 | $+92.11 | NO EDGE |
| Lean (bet the side BTC is on now) | 703 | 84.9% | 81.3% | +0.036 | +0.011 to +0.061 | $+251.94 | PASSES |
| Edge (model beats the ask by 3c+) | 975 | 14.4% | 11.6% | +0.028 | +0.011 to +0.044 | $+268.37 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0890 vs market 0.0934 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1168, bias $-0.03, sd $0.48 (set BASIS_SD near 0)
- spot at open: n=1167, bias $-5.14, sd $20.52 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1350 | 683 | 55% | 57% |
| 60%-70% | 1235 | 737 | 65% | 70% |
| 70%-80% | 1038 | 677 | 75% | 80% |
| 80%-90% | 1920 | 835 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1120 | 5374 | 0.1588 | 0.1609 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1168 (1120 with decision logging, v16+)
- Markets with a signal: 450
- Alerts attempted: 202 · delivered: 197 · delivery failed: 5
- Simulated fills (quote available, size not verified): 63
- Expired alerts: 134 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 179 markets, would have won 116, +79.25 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 96 markets, would have won 71, +207.48 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 11 markets, would have won 8, +14.02 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 178/197 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1154 · valid comparisons: 1094
- Missing/untrusted: 26 sampling gaps (>6s hole or <20 samples), 34 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.10, typical gap $4.62, worst $21.03
- Coinbase would have named the wrong winner: 42/1094 (3.8%)
- Rounds settling within $10 of the target: 171, wrong winner 41 (24%)
- Rounds settling within $25 of the target: 425, wrong winner 42 (10%)
- Rounds settling within $50 of the target: 693, wrong winner 42 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 197 (goal: 300)
- Simulated paper trades: 63 · no-trade (expired/unconfirmed): 134
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 29/63 = 46% vs break-even 47.4% (price paid + fee)
- Paper P&L after fees: -17.36 at $10 a trade · max drawdown: -74.45

## Ticket speed (measured, not assumed)

- Tickets: 202
- Coinbase trade -> we received it: median 1011 ms (worst 9865)
- Coinbase request round trip: median 14 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 240)
- Decision -> Discord accepted: median 1546 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 87/197 | 110 | 0 | +80.47 |
| 10s | 85/197 | 112 | 0 | +51.11 |
| 20s | 78/197 | 119 | 0 | +50.90 |
| 30s | 63/197 | 134 | 0 | -17.36 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 105 · loops: 173197 · loops over 5s: 19 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

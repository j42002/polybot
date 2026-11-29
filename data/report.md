# polybot report

Updated 2026-11-29 13:03 UTC | 5551 checkpoints logged | 5345 graded | 1125 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1077 settled rounds observed · 197 alerts (192 delivered) · **61 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 42/1052 valid rounds (4.0%) where Coinbase points at the wrong winner · missing 58
2. **Model vs market accuracy (Brier, lower is better):** model 0.1575 vs market 0.1601 on 1077 rounds -> model sharper
3. **Simulated profit after fees:** -21.33 on 61 trades of $10 · win rate 46% vs break-even 47%, 95% range per trade -3.33 to +2.63
4. **Quote available at simulated tap (size not verified):** 5s 84/192 · 10s 82/192 · 20s 75/192 · 30s 61/192
5. **Max drawdown:** -74.45
6. **Loop health and missing data:** 101 runs, stalls over 5s 18/166598 loops, longest BTC price gap 21.8s · checks with no market quote 110/5279 (book fallback used 2151) · bad close samples 24 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 61/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 61/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 116/192 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 61 tickets at every delay (right 28/61): 5s -49.20 · 10s -51.36 · 20s -38.89 · 30s -21.33. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 23, of which right 17/23. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1053 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1050 | 67.8% | 65.0% | +0.028 | +0.001 to +0.056 | $+297.69 | PASSES |
| Lean (bet the side BTC is on now) | 1053 | 68.1% | 67.0% | +0.011 | -0.017 to +0.038 | $+112.09 | NO EDGE |
| Edge (model beats the ask by 3c+) | 564 | 50.7% | 43.0% | +0.077 | +0.040 to +0.114 | $+434.23 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 275 | 64.4% | 51.8% | +0.125 | +0.069 to +0.182 | $+345.02 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2114 -> **model is sharper**

## 3:30 left (1071 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1065 | 66.0% | 63.4% | +0.026 | -0.000 to +0.052 | $+273.35 | NO EDGE |
| Lean (bet the side BTC is on now) | 1070 | 71.3% | 71.2% | +0.001 | -0.025 to +0.027 | $+13.82 | NO EDGE |
| Edge (model beats the ask by 3c+) | 619 | 38.4% | 35.9% | +0.025 | -0.009 to +0.059 | $+155.84 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 128 | 55.5% | 51.6% | +0.039 | -0.046 to +0.123 | $+49.44 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1890 vs market 0.1894 -> **model is sharper**

## 3:00 left (1077 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1072 | 65.4% | 62.7% | +0.027 | +0.002 to +0.051 | $+287.88 | PASSES |
| Lean (bet the side BTC is on now) | 1073 | 75.7% | 74.4% | +0.013 | -0.012 to +0.037 | $+138.99 | NO EDGE |
| Edge (model beats the ask by 3c+) | 680 | 34.0% | 31.3% | +0.027 | -0.003 to +0.057 | $+181.37 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 63 | 82.5% | 71.9% | +0.107 | +0.012 to +0.202 | $+67.34 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1676 vs market 0.1693 -> **model is sharper**

## 2:00 left (1079 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1024 | 60.7% | 58.5% | +0.022 | +0.000 to +0.044 | $+225.37 | PASSES |
| Lean (bet the side BTC is on now) | 1004 | 82.2% | 80.1% | +0.021 | -0.001 to +0.043 | $+210.76 | NO EDGE |
| Edge (model beats the ask by 3c+) | 803 | 22.8% | 20.8% | +0.020 | -0.003 to +0.042 | $+156.82 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 32 | 90.6% | 74.2% | +0.164 | +0.062 to +0.266 | $+52.43 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1276 vs market 0.1267 -> **market is sharper**

## 1:00 left (1065 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 805 | 48.4% | 47.3% | +0.012 | -0.010 to +0.034 | $+93.57 | NO EDGE |
| Lean (bet the side BTC is on now) | 676 | 85.2% | 81.4% | +0.038 | +0.012 to +0.064 | $+254.58 | PASSES |
| Edge (model beats the ask by 3c+) | 941 | 14.8% | 11.7% | +0.031 | +0.014 to +0.048 | $+290.38 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0881 vs market 0.0945 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1125, bias $-0.03, sd $0.49 (set BASIS_SD near 0)
- spot at open: n=1124, bias $-4.99, sd $20.62 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1291 | 654 | 55% | 57% |
| 60%-70% | 1182 | 705 | 65% | 70% |
| 70%-80% | 1003 | 651 | 75% | 80% |
| 80%-90% | 1858 | 802 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1077 | 5165 | 0.1575 | 0.1601 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1125 (1077 with decision logging, v16+)
- Markets with a signal: 438
- Alerts attempted: 197 · delivered: 192 · delivery failed: 5
- Simulated fills (quote available, size not verified): 61
- Expired alerts: 131 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 173 markets, would have won 112, +68.52 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 94 markets, would have won 70, +206.84 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 11 markets, would have won 8, +14.02 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 174/192 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1110 · valid comparisons: 1052
- Missing/untrusted: 24 sampling gaps (>6s hole or <20 samples), 34 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-3.94, typical gap $4.57, worst $21.03
- Coinbase would have named the wrong winner: 42/1052 (4.0%)
- Rounds settling within $10 of the target: 170, wrong winner 41 (24%)
- Rounds settling within $25 of the target: 410, wrong winner 42 (10%)
- Rounds settling within $50 of the target: 668, wrong winner 42 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 192 (goal: 300)
- Simulated paper trades: 61 · no-trade (expired/unconfirmed): 131
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 28/61 = 46% vs break-even 47.3% (price paid + fee)
- Paper P&L after fees: -21.33 at $10 a trade · max drawdown: -74.45

## Ticket speed (measured, not assumed)

- Tickets: 197
- Coinbase trade -> we received it: median 1001 ms (worst 9137)
- Coinbase request round trip: median 14 ms (worst 106)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 240)
- Decision -> Discord accepted: median 1546 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 84/192 | 108 | 0 | +64.20 |
| 10s | 82/192 | 110 | 0 | +34.84 |
| 20s | 75/192 | 117 | 0 | +34.63 |
| 30s | 61/192 | 131 | 0 | -21.33 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 101 · loops: 166598 · loops over 5s: 18 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

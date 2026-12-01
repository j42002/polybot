# polybot report

Updated 2026-12-01 13:01 UTC | 8260 checkpoints logged | 7980 graded | 1680 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1632 settled rounds observed · 284 alerts (278 delivered) · **94 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 60/1590 valid rounds (3.8%) where Coinbase points at the wrong winner · missing 90
2. **Model vs market accuracy (Brier, lower is better):** model 0.1586 vs market 0.1609 on 1632 rounds -> model sharper
3. **Simulated profit after fees:** -109.39 on 94 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -3.51 to +1.18
4. **Quote available at simulated tap (size not verified):** 5s 142/278 · 10s 136/278 · 20s 122/278 · 30s 94/278
5. **Max drawdown:** -157.53
6. **Loop health and missing data:** 153 runs, stalls over 5s 20/252389 loops, longest BTC price gap 21.8s · checks with no market quote 181/7988 (book fallback used 3268) · bad close samples 36 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 94/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 94/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 162/278 delivered alerts (58%) vs average break-even 51% at the alert price.
- Same 94 tickets at every delay (right 40/94): 5s -128.45 · 10s -130.46 · 20s -122.58 · 30s -109.39. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 48, of which right 29/48. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1553 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1550 | 67.6% | 65.5% | +0.021 | -0.002 to +0.043 | $+321.26 | NO EDGE |
| Lean (bet the side BTC is on now) | 1553 | 67.3% | 67.6% | -0.003 | -0.026 to +0.020 | $-47.33 | NO EDGE |
| Edge (model beats the ask by 3c+) | 849 | 47.5% | 41.3% | +0.061 | +0.031 to +0.091 | $+519.62 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 390 | 63.3% | 51.6% | +0.117 | +0.069 to +0.165 | $+456.65 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2050 vs market 0.2107 -> **model is sharper**

## 3:30 left (1607 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1599 | 65.2% | 64.2% | +0.010 | -0.012 to +0.031 | $+153.12 | NO EDGE |
| Lean (bet the side BTC is on now) | 1605 | 71.0% | 71.7% | -0.008 | -0.029 to +0.014 | $-122.91 | NO EDGE |
| Edge (model beats the ask by 3c+) | 954 | 38.4% | 34.8% | +0.035 | +0.008 to +0.063 | $+337.77 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 181 | 54.7% | 50.9% | +0.038 | -0.033 to +0.109 | $+68.40 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1879 vs market 0.1892 -> **model is sharper**

## 3:00 left (1612 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1600 | 66.5% | 62.9% | +0.036 | +0.016 to +0.056 | $+573.08 | PASSES |
| Lean (bet the side BTC is on now) | 1602 | 75.0% | 74.8% | +0.002 | -0.019 to +0.022 | $+25.21 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1034 | 33.8% | 30.4% | +0.033 | +0.009 to +0.058 | $+346.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 92 | 85.9% | 71.8% | +0.141 | +0.069 to +0.213 | $+129.74 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1673 vs market 0.1700 -> **model is sharper**

## 2:00 left (1616 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1512 | 60.3% | 58.5% | +0.017 | -0.001 to +0.036 | $+263.71 | NO EDGE |
| Lean (bet the side BTC is on now) | 1479 | 81.5% | 79.9% | +0.015 | -0.003 to +0.034 | $+226.76 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1212 | 22.2% | 20.6% | +0.016 | -0.002 to +0.035 | $+195.45 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 46 | 87.0% | 72.9% | +0.141 | +0.042 to +0.239 | $+64.71 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1306 vs market 0.1295 -> **market is sharper**

## 1:00 left (1592 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1187 | 48.8% | 46.4% | +0.024 | +0.006 to +0.042 | $+284.95 | PASSES |
| Lean (bet the side BTC is on now) | 982 | 84.5% | 81.1% | +0.035 | +0.013 to +0.056 | $+339.81 | PASSES |
| Edge (model beats the ask by 3c+) | 1414 | 14.1% | 11.5% | +0.026 | +0.013 to +0.040 | $+369.03 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0895 vs market 0.0933 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1680, bias $-0.02, sd $0.40 (set BASIS_SD near 0)
- spot at open: n=1679, bias $-5.98, sd $22.10 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1891 | 959 | 55% | 55% |
| 60%-70% | 1748 | 1033 | 65% | 68% |
| 70%-80% | 1470 | 966 | 75% | 80% |
| 80%-90% | 2860 | 1233 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1632 | 7800 | 0.1586 | 0.1609 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1680 (1632 with decision logging, v16+)
- Markets with a signal: 630
- Alerts attempted: 284 · delivered: 278 · delivery failed: 6
- Simulated fills (quote available, size not verified): 94
- Expired alerts: 184 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 248 markets, would have won 163, +139.07 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 133 markets, would have won 102, +313.98 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 17 markets, would have won 12, +15.00 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 247/278 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1680 · valid comparisons: 1590
- Missing/untrusted: 36 sampling gaps (>6s hole or <20 samples), 54 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.11, typical gap $5.18, worst $23.86
- Coinbase would have named the wrong winner: 60/1590 (3.8%)
- Rounds settling within $10 of the target: 220, wrong winner 56 (25%)
- Rounds settling within $25 of the target: 558, wrong winner 60 (11%)
- Rounds settling within $50 of the target: 938, wrong winner 60 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 278 (goal: 300)
- Simulated paper trades: 94 · no-trade (expired/unconfirmed): 184
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 40/94 = 43% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -109.39 at $10 a trade · max drawdown: -157.53

## Ticket speed (measured, not assumed)

- Tickets: 284
- Coinbase trade -> we received it: median 1040 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 240)
- Decision -> Discord accepted: median 1547 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 142/278 | 136 | 0 | -48.88 |
| 10s | 136/278 | 142 | 0 | -54.92 |
| 20s | 122/278 | 156 | 0 | -49.39 |
| 30s | 94/278 | 184 | 0 | -109.39 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 153 · loops: 252389 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

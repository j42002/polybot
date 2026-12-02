# polybot report

Updated 2026-12-02 00:06 UTC | 8884 checkpoints logged | 8587 graded | 1808 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1760 settled rounds observed · 302 alerts (296 delivered) · **97 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 64/1714 valid rounds (3.7%) where Coinbase points at the wrong winner · missing 97
2. **Model vs market accuracy (Brier, lower is better):** model 0.1562 vs market 0.1583 on 1760 rounds -> model sharper
3. **Simulated profit after fees:** -114.66 on 97 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.50 to +1.13
4. **Quote available at simulated tap (size not verified):** 5s 149/296 · 10s 140/296 · 20s 126/296 · 30s 97/296
5. **Max drawdown:** -167.79
6. **Loop health and missing data:** 165 runs, stalls over 5s 20/272187 loops, longest BTC price gap 21.8s · checks with no market quote 198/8612 (book fallback used 3541) · bad close samples 38 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 97/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 97/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 175/296 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 97 tickets at every delay (right 41/97): 5s -132.82 · 10s -134.80 · 20s -127.62 · 30s -114.66. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 52, of which right 32/52. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1667 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1664 | 67.7% | 65.6% | +0.020 | -0.001 to +0.042 | $+341.07 | NO EDGE |
| Lean (bet the side BTC is on now) | 1667 | 67.6% | 67.8% | -0.002 | -0.023 to +0.020 | $-25.68 | NO EDGE |
| Edge (model beats the ask by 3c+) | 904 | 46.8% | 40.9% | +0.059 | +0.030 to +0.089 | $+536.99 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 404 | 63.4% | 51.7% | +0.117 | +0.070 to +0.164 | $+471.91 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2092 -> **model is sharper**

## 3:30 left (1731 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1723 | 65.6% | 64.4% | +0.012 | -0.009 to +0.032 | $+202.62 | NO EDGE |
| Lean (bet the side BTC is on now) | 1729 | 71.9% | 71.9% | -0.001 | -0.021 to +0.020 | $-9.09 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1027 | 37.5% | 34.5% | +0.030 | +0.004 to +0.056 | $+309.82 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 194 | 55.7% | 50.8% | +0.049 | -0.020 to +0.117 | $+94.54 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1853 vs market 0.1862 -> **model is sharper**

## 3:00 left (1737 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1724 | 67.3% | 63.5% | +0.038 | +0.019 to +0.057 | $+654.20 | PASSES |
| Lean (bet the side BTC is on now) | 1726 | 75.7% | 75.2% | +0.005 | -0.015 to +0.024 | $+81.34 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1118 | 32.9% | 29.9% | +0.031 | +0.008 to +0.053 | $+342.38 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 96 | 86.5% | 71.9% | +0.146 | +0.076 to +0.215 | $+139.91 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1641 vs market 0.1662 -> **model is sharper**

## 2:00 left (1739 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1622 | 60.2% | 58.6% | +0.016 | -0.001 to +0.034 | $+261.63 | NO EDGE |
| Lean (bet the side BTC is on now) | 1586 | 81.5% | 80.2% | +0.013 | -0.005 to +0.030 | $+199.60 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1307 | 21.5% | 20.0% | +0.015 | -0.003 to +0.032 | $+190.11 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 48 | 87.5% | 72.7% | +0.148 | +0.053 to +0.242 | $+70.91 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1275 -> **market is sharper**

## 1:00 left (1713 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1274 | 48.5% | 45.8% | +0.027 | +0.010 to +0.044 | $+342.56 | PASSES |
| Lean (bet the side BTC is on now) | 1048 | 85.0% | 81.3% | +0.037 | +0.016 to +0.058 | $+388.10 | PASSES |
| Edge (model beats the ask by 3c+) | 1527 | 14.1% | 11.4% | +0.027 | +0.014 to +0.040 | $+413.96 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0870 vs market 0.0914 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1808, bias $-0.02, sd $0.38 (set BASIS_SD near 0)
- spot at open: n=1807, bias $-5.94, sd $22.27 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2017 | 1023 | 55% | 56% |
| 60%-70% | 1863 | 1108 | 65% | 69% |
| 70%-80% | 1572 | 1034 | 75% | 81% |
| 80%-90% | 3124 | 1336 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1760 | 8407 | 0.1562 | 0.1583 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1808 (1760 with decision logging, v16+)
- Markets with a signal: 660
- Alerts attempted: 302 · delivered: 296 · delivery failed: 6
- Simulated fills (quote available, size not verified): 97
- Expired alerts: 199 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 256 markets, would have won 167, +127.47 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 140 markets, would have won 109, +346.87 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 17 markets, would have won 12, +15.00 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 263/296 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1811 · valid comparisons: 1714
- Missing/untrusted: 38 sampling gaps (>6s hole or <20 samples), 59 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.04, typical gap $5.09, worst $23.86
- Coinbase would have named the wrong winner: 64/1714 (3.7%)
- Rounds settling within $10 of the target: 232, wrong winner 60 (26%)
- Rounds settling within $25 of the target: 584, wrong winner 64 (11%)
- Rounds settling within $50 of the target: 988, wrong winner 64 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 296 (goal: 300)
- Simulated paper trades: 97 · no-trade (expired/unconfirmed): 199
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 41/97 = 42% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -114.66 at $10 a trade · max drawdown: -167.79

## Ticket speed (measured, not assumed)

- Tickets: 302
- Coinbase trade -> we received it: median 1027 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1556 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 149/296 | 147 | 0 | -34.70 |
| 10s | 140/296 | 156 | 0 | -69.81 |
| 20s | 126/296 | 170 | 0 | -64.98 |
| 30s | 97/296 | 199 | 0 | -114.66 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 165 · loops: 272187 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

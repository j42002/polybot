# polybot report

Updated 2026-12-02 17:38 UTC | 9881 checkpoints logged | 9544 graded | 2013 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1965 settled rounds observed · 319 alerts (313 delivered) · **100 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 71/1916 valid rounds (3.7%) where Coinbase points at the wrong winner · missing 104
2. **Model vs market accuracy (Brier, lower is better):** model 0.1563 vs market 0.1579 on 1965 rounds -> model sharper
3. **Simulated profit after fees:** -127.91 on 100 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.55 to +0.99
4. **Quote available at simulated tap (size not verified):** 5s 155/313 · 10s 146/313 · 20s 132/313 · 30s 100/313
5. **Max drawdown:** -184.12
6. **Loop health and missing data:** 184 runs, stalls over 5s 20/303536 loops, longest BTC price gap 21.8s · checks with no market quote 241/9609 (book fallback used 3969) · bad close samples 41 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 100/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 100/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 187/313 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 100 tickets at every delay (right 42/100): 5s -144.10 · 10s -146.08 · 20s -140.74 · 30s -127.91. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 55, of which right 35/55. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1845 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1842 | 67.6% | 65.8% | +0.018 | -0.003 to +0.039 | $+329.02 | NO EDGE |
| Lean (bet the side BTC is on now) | 1845 | 67.9% | 68.0% | -0.002 | -0.023 to +0.019 | $-32.17 | NO EDGE |
| Edge (model beats the ask by 3c+) | 991 | 45.7% | 40.0% | +0.057 | +0.029 to +0.084 | $+562.78 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 433 | 62.8% | 51.5% | +0.113 | +0.068 to +0.158 | $+490.23 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2026 vs market 0.2078 -> **model is sharper**

## 3:30 left (1926 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1917 | 65.8% | 64.5% | +0.014 | -0.006 to +0.033 | $+259.10 | NO EDGE |
| Lean (bet the side BTC is on now) | 1923 | 72.4% | 72.2% | +0.002 | -0.018 to +0.021 | $+29.99 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1141 | 36.2% | 33.6% | +0.026 | +0.002 to +0.051 | $+298.57 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 205 | 55.1% | 50.7% | +0.045 | -0.022 to +0.111 | $+91.61 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1846 -> **model is sharper**

## 3:00 left (1932 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1914 | 66.9% | 63.7% | +0.032 | +0.014 to +0.051 | $+621.18 | PASSES |
| Lean (bet the side BTC is on now) | 1917 | 76.0% | 75.5% | +0.005 | -0.013 to +0.023 | $+95.51 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1260 | 32.3% | 29.3% | +0.030 | +0.008 to +0.051 | $+375.97 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 102 | 86.3% | 72.0% | +0.143 | +0.075 to +0.211 | $+146.05 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1643 vs market 0.1655 -> **model is sharper**

## 2:00 left (1935 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1802 | 59.9% | 58.6% | +0.013 | -0.004 to +0.030 | $+235.33 | NO EDGE |
| Lean (bet the side BTC is on now) | 1760 | 81.5% | 80.5% | +0.010 | -0.007 to +0.027 | $+168.68 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1467 | 20.9% | 19.6% | +0.012 | -0.005 to +0.029 | $+178.59 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 55 | 85.5% | 72.5% | +0.130 | +0.035 to +0.224 | $+71.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1299 vs market 0.1285 -> **market is sharper**

## 1:00 left (1906 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1407 | 48.5% | 46.0% | +0.025 | +0.009 to +0.041 | $+353.79 | PASSES |
| Lean (bet the side BTC is on now) | 1153 | 84.6% | 81.4% | +0.033 | +0.013 to +0.052 | $+375.47 | PASSES |
| Edge (model beats the ask by 3c+) | 1707 | 14.1% | 11.3% | +0.027 | +0.015 to +0.039 | $+462.69 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0887 vs market 0.0922 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2013, bias $-0.02, sd $0.36 (set BASIS_SD near 0)
- spot at open: n=2012, bias $-5.65, sd $22.07 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2221 | 1121 | 55% | 56% |
| 60%-70% | 2057 | 1228 | 65% | 70% |
| 70%-80% | 1744 | 1153 | 75% | 80% |
| 80%-90% | 3511 | 1501 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1965 | 9364 | 0.1563 | 0.1579 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2013 (1965 with decision logging, v16+)
- Markets with a signal: 707
- Alerts attempted: 319 · delivered: 313 · delivery failed: 6
- Simulated fills (quote available, size not verified): 100
- Expired alerts: 213 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 280 markets, would have won 180, +124.72 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 149 markets, would have won 113, +336.20 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 280/313 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2020 · valid comparisons: 1916
- Missing/untrusted: 41 sampling gaps (>6s hole or <20 samples), 63 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.84, typical gap $5.01, worst $23.86
- Coinbase would have named the wrong winner: 71/1916 (3.7%)
- Rounds settling within $10 of the target: 258, wrong winner 67 (26%)
- Rounds settling within $25 of the target: 633, wrong winner 71 (11%)
- Rounds settling within $50 of the target: 1091, wrong winner 71 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 313 (goal: 300)
- Simulated paper trades: 100 · no-trade (expired/unconfirmed): 213
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 42/100 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -127.91 at $10 a trade · max drawdown: -184.12

## Ticket speed (measured, not assumed)

- Tickets: 319
- Coinbase trade -> we received it: median 1011 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1569 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 155/313 | 158 | 0 | -9.82 |
| 10s | 146/313 | 167 | 0 | -44.93 |
| 20s | 132/313 | 181 | 0 | -41.94 |
| 30s | 100/313 | 213 | 0 | -127.91 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 184 · loops: 303536 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

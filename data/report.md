# polybot report

Updated 2026-12-02 12:06 UTC | 9564 checkpoints logged | 9244 graded | 1947 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1899 settled rounds observed · 315 alerts (309 delivered) · **100 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 68/1849 valid rounds (3.7%) where Coinbase points at the wrong winner · missing 105
2. **Model vs market accuracy (Brier, lower is better):** model 0.1557 vs market 0.1572 on 1899 rounds -> model sharper
3. **Simulated profit after fees:** -127.91 on 100 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.55 to +0.99
4. **Quote available at simulated tap (size not verified):** 5s 154/309 · 10s 145/309 · 20s 131/309 · 30s 100/309
5. **Max drawdown:** -184.12
6. **Loop health and missing data:** 178 runs, stalls over 5s 20/293636 loops, longest BTC price gap 21.8s · checks with no market quote 222/9292 (book fallback used 3849) · bad close samples 41 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 100/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 100/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 184/309 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 100 tickets at every delay (right 42/100): 5s -144.10 · 10s -146.08 · 20s -140.74 · 30s -127.91. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 54, of which right 34/54. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1787 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1784 | 67.8% | 65.8% | +0.021 | -0.000 to +0.042 | $+368.07 | NO EDGE |
| Lean (bet the side BTC is on now) | 1787 | 67.9% | 67.9% | -0.000 | -0.022 to +0.021 | $-8.25 | NO EDGE |
| Edge (model beats the ask by 3c+) | 968 | 45.7% | 40.2% | +0.055 | +0.027 to +0.083 | $+529.00 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 427 | 62.8% | 51.6% | +0.112 | +0.066 to +0.157 | $+477.08 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2022 vs market 0.2071 -> **model is sharper**

## 3:30 left (1867 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1858 | 65.5% | 64.4% | +0.011 | -0.009 to +0.030 | $+198.45 | NO EDGE |
| Lean (bet the side BTC is on now) | 1864 | 72.3% | 72.2% | +0.001 | -0.019 to +0.020 | $+13.98 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1110 | 36.4% | 33.8% | +0.026 | +0.001 to +0.051 | $+290.92 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 202 | 55.0% | 50.6% | +0.044 | -0.023 to +0.111 | $+88.41 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1842 -> **model is sharper**

## 3:00 left (1872 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1856 | 67.0% | 63.6% | +0.034 | +0.016 to +0.052 | $+632.42 | PASSES |
| Lean (bet the side BTC is on now) | 1858 | 76.2% | 75.4% | +0.008 | -0.011 to +0.026 | $+145.76 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1219 | 32.6% | 29.5% | +0.030 | +0.009 to +0.052 | $+371.55 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 100 | 87.0% | 71.9% | +0.151 | +0.084 to +0.218 | $+151.12 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1634 vs market 0.1649 -> **model is sharper**

## 2:00 left (1873 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1743 | 60.1% | 58.5% | +0.016 | -0.001 to +0.033 | $+279.19 | NO EDGE |
| Lean (bet the side BTC is on now) | 1702 | 81.6% | 80.4% | +0.011 | -0.006 to +0.029 | $+194.90 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1414 | 20.7% | 19.6% | +0.011 | -0.006 to +0.027 | $+149.01 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 52 | 84.6% | 72.5% | +0.121 | +0.021 to +0.221 | $+62.79 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1271 -> **market is sharper**

## 1:00 left (1845 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1366 | 48.4% | 45.8% | +0.026 | +0.010 to +0.043 | $+356.84 | PASSES |
| Lean (bet the side BTC is on now) | 1117 | 84.7% | 81.4% | +0.033 | +0.013 to +0.053 | $+370.56 | PASSES |
| Edge (model beats the ask by 3c+) | 1649 | 14.2% | 11.4% | +0.028 | +0.015 to +0.040 | $+457.07 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0880 vs market 0.0918 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1947, bias $-0.02, sd $0.37 (set BASIS_SD near 0)
- spot at open: n=1946, bias $-5.57, sd $21.96 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2152 | 1090 | 55% | 56% |
| 60%-70% | 2002 | 1188 | 65% | 70% |
| 70%-80% | 1682 | 1110 | 75% | 81% |
| 80%-90% | 3397 | 1447 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1899 | 9064 | 0.1557 | 0.1572 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1947 (1899 with decision logging, v16+)
- Markets with a signal: 696
- Alerts attempted: 315 · delivered: 309 · delivery failed: 6
- Simulated fills (quote available, size not verified): 100
- Expired alerts: 209 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 272 markets, would have won 175, +117.92 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 148 markets, would have won 112, +332.62 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 276/309 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1954 · valid comparisons: 1849
- Missing/untrusted: 41 sampling gaps (>6s hole or <20 samples), 64 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.84, typical gap $5.07, worst $23.86
- Coinbase would have named the wrong winner: 68/1849 (3.7%)
- Rounds settling within $10 of the target: 251, wrong winner 64 (25%)
- Rounds settling within $25 of the target: 620, wrong winner 68 (11%)
- Rounds settling within $50 of the target: 1060, wrong winner 68 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 309 (goal: 300)
- Simulated paper trades: 100 · no-trade (expired/unconfirmed): 209
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 42/100 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -127.91 at $10 a trade · max drawdown: -184.12

## Ticket speed (measured, not assumed)

- Tickets: 315
- Coinbase trade -> we received it: median 1022 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1563 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 154/309 | 155 | 0 | -22.02 |
| 10s | 145/309 | 164 | 0 | -57.13 |
| 20s | 131/309 | 178 | 0 | -54.14 |
| 30s | 100/309 | 209 | 0 | -127.91 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 178 · loops: 293636 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

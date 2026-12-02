# polybot report

Updated 2026-12-02 19:32 UTC | 9985 checkpoints logged | 9647 graded | 2034 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1986 settled rounds observed · 321 alerts (315 delivered) · **100 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 71/1936 valid rounds (3.7%) where Coinbase points at the wrong winner · missing 106
2. **Model vs market accuracy (Brier, lower is better):** model 0.1561 vs market 0.1576 on 1986 rounds -> model sharper
3. **Simulated profit after fees:** -127.91 on 100 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.55 to +0.99
4. **Quote available at simulated tap (size not verified):** 5s 156/315 · 10s 147/315 · 20s 132/315 · 30s 100/315
5. **Max drawdown:** -184.12
6. **Loop health and missing data:** 186 runs, stalls over 5s 20/306836 loops, longest BTC price gap 21.8s · checks with no market quote 241/9713 (book fallback used 4004) · bad close samples 41 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 100/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 100/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 189/315 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 100 tickets at every delay (right 42/100): 5s -144.10 · 10s -146.08 · 20s -140.74 · 30s -127.91. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 56, of which right 36/56. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1866 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1863 | 67.6% | 65.8% | +0.019 | -0.002 to +0.039 | $+348.71 | NO EDGE |
| Lean (bet the side BTC is on now) | 1866 | 67.9% | 68.0% | -0.001 | -0.022 to +0.020 | $-21.47 | NO EDGE |
| Edge (model beats the ask by 3c+) | 999 | 45.5% | 40.0% | +0.056 | +0.028 to +0.083 | $+554.82 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 435 | 63.0% | 51.5% | +0.115 | +0.070 to +0.160 | $+499.87 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2027 vs market 0.2077 -> **model is sharper**

## 3:30 left (1947 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1938 | 66.1% | 64.6% | +0.015 | -0.004 to +0.035 | $+299.79 | NO EDGE |
| Lean (bet the side BTC is on now) | 1944 | 72.5% | 72.2% | +0.002 | -0.017 to +0.022 | $+48.28 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1149 | 36.3% | 33.6% | +0.027 | +0.003 to +0.051 | $+311.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 208 | 55.8% | 50.7% | +0.051 | -0.016 to +0.117 | $+105.23 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1843 -> **model is sharper**

## 3:00 left (1953 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1935 | 67.1% | 63.9% | +0.032 | +0.014 to +0.050 | $+620.29 | PASSES |
| Lean (bet the side BTC is on now) | 1938 | 76.0% | 75.6% | +0.005 | -0.014 to +0.023 | $+88.03 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1274 | 32.0% | 29.2% | +0.028 | +0.007 to +0.049 | $+357.86 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 103 | 86.4% | 71.9% | +0.145 | +0.078 to +0.212 | $+149.43 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1639 vs market 0.1650 -> **model is sharper**

## 2:00 left (1956 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1819 | 60.1% | 58.7% | +0.014 | -0.002 to +0.031 | $+257.13 | NO EDGE |
| Lean (bet the side BTC is on now) | 1777 | 81.5% | 80.6% | +0.009 | -0.008 to +0.026 | $+160.12 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1485 | 20.7% | 19.5% | +0.012 | -0.005 to +0.028 | $+174.75 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 55 | 85.5% | 72.5% | +0.130 | +0.035 to +0.224 | $+71.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1295 vs market 0.1281 -> **market is sharper**

## 1:00 left (1925 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1420 | 48.5% | 45.9% | +0.025 | +0.009 to +0.041 | $+357.40 | PASSES |
| Lean (bet the side BTC is on now) | 1161 | 84.8% | 81.5% | +0.033 | +0.013 to +0.053 | $+382.26 | PASSES |
| Edge (model beats the ask by 3c+) | 1725 | 14.0% | 11.3% | +0.027 | +0.015 to +0.039 | $+461.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0881 vs market 0.0916 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2034, bias $-0.02, sd $0.36 (set BASIS_SD near 0)
- spot at open: n=2033, bias $-5.58, sd $22.02 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2236 | 1131 | 55% | 56% |
| 60%-70% | 2079 | 1241 | 65% | 70% |
| 70%-80% | 1761 | 1165 | 75% | 81% |
| 80%-90% | 3560 | 1522 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1986 | 9467 | 0.1561 | 0.1576 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2034 (1986 with decision logging, v16+)
- Markets with a signal: 713
- Alerts attempted: 321 · delivered: 315 · delivery failed: 6
- Simulated fills (quote available, size not verified): 100
- Expired alerts: 215 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 282 markets, would have won 182, +131.97 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 151 markets, would have won 115, +346.24 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 282/315 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2042 · valid comparisons: 1936
- Missing/untrusted: 41 sampling gaps (>6s hole or <20 samples), 65 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.79, typical gap $5.01, worst $23.86
- Coinbase would have named the wrong winner: 71/1936 (3.7%)
- Rounds settling within $10 of the target: 258, wrong winner 67 (26%)
- Rounds settling within $25 of the target: 637, wrong winner 71 (11%)
- Rounds settling within $50 of the target: 1100, wrong winner 71 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 315 (goal: 300)
- Simulated paper trades: 100 · no-trade (expired/unconfirmed): 215
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 42/100 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -127.91 at $10 a trade · max drawdown: -184.12

## Ticket speed (measured, not assumed)

- Tickets: 321
- Coinbase trade -> we received it: median 1011 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 278)
- Decision -> Discord accepted: median 1563 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 156/315 | 159 | 0 | +6.61 |
| 10s | 147/315 | 168 | 0 | -28.50 |
| 20s | 132/315 | 183 | 0 | -41.94 |
| 30s | 100/315 | 215 | 0 | -127.91 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 186 · loops: 306836 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

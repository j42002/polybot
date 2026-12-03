# polybot report

Updated 2026-12-03 17:20 UTC | 11190 checkpoints logged | 10812 graded | 2281 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2233 settled rounds observed · 349 alerts (343 delivered) · **106 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 77/2165 valid rounds (3.6%) where Coinbase points at the wrong winner · missing 130
2. **Model vs market accuracy (Brier, lower is better):** model 0.1566 vs market 0.1589 on 2233 rounds -> model sharper
3. **Simulated profit after fees:** -140.99 on 106 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.54 to +0.88
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 106 trades at the live 0.11 coefficient -150.08 · zero fee -83.55. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 176/343 · 10s 166/343 · 20s 147/343 · 30s 106/343
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 209 runs, stalls over 5s 20/344786 loops, longest BTC price gap 21.8s · checks with no market quote 282/10918 (book fallback used 4507) · bad close samples 44 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 106/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 106/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 203/343 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 106 tickets at every delay (right 44/106): 5s -166.35 · 10s -168.44 · 20s -153.86 · 30s -140.99. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 70, of which right 45/70. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2082 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2070 | 66.9% | 65.8% | +0.011 | -0.009 to +0.030 | $+220.86 | NO EDGE |
| Lean (bet the side BTC is on now) | 2073 | 67.4% | 68.0% | -0.006 | -0.026 to +0.013 | $-130.57 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1097 | 45.3% | 39.4% | +0.059 | +0.033 to +0.085 | $+647.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 467 | 62.5% | 51.3% | +0.113 | +0.069 to +0.156 | $+526.39 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2102 -> **model is sharper**

## 3:30 left (2185 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2164 | 65.9% | 64.6% | +0.013 | -0.005 to +0.032 | $+290.74 | NO EDGE |
| Lean (bet the side BTC is on now) | 2170 | 72.5% | 72.1% | +0.004 | -0.014 to +0.022 | $+91.67 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1284 | 36.7% | 33.2% | +0.034 | +0.011 to +0.058 | $+441.10 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 240 | 57.5% | 50.8% | +0.067 | +0.005 to +0.128 | $+160.19 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1851 vs market 0.1870 -> **model is sharper**

## 3:00 left (2193 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2161 | 67.1% | 64.0% | +0.031 | +0.014 to +0.048 | $+672.32 | PASSES |
| Lean (bet the side BTC is on now) | 2164 | 75.9% | 75.6% | +0.003 | -0.014 to +0.020 | $+65.95 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1422 | 31.9% | 28.9% | +0.030 | +0.010 to +0.051 | $+430.83 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 105 | 85.7% | 72.0% | +0.137 | +0.068 to +0.205 | $+143.70 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1647 vs market 0.1657 -> **model is sharper**

## 2:00 left (2193 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2030 | 60.6% | 59.2% | +0.014 | -0.002 to +0.030 | $+288.84 | NO EDGE |
| Lean (bet the side BTC is on now) | 1987 | 81.3% | 80.6% | +0.007 | -0.009 to +0.023 | $+138.17 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1659 | 20.9% | 19.3% | +0.015 | -0.001 to +0.031 | $+252.86 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 59 | 86.4% | 72.7% | +0.137 | +0.048 to +0.226 | $+80.90 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1298 vs market 0.1291 -> **market is sharper**

## 1:00 left (2159 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1578 | 48.8% | 46.1% | +0.027 | +0.012 to +0.043 | $+429.98 | PASSES |
| Lean (bet the side BTC is on now) | 1298 | 85.1% | 81.5% | +0.036 | +0.017 to +0.055 | $+466.56 | PASSES |
| Edge (model beats the ask by 3c+) | 1929 | 14.1% | 11.4% | +0.027 | +0.015 to +0.038 | $+515.71 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0875 vs market 0.0916 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2276, bias $-0.02, sd $0.34 (set BASIS_SD near 0)
- spot at open: n=2275, bias $-5.15, sd $27.34 (set BASIS_SD near 27)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2540 | 1286 | 55% | 56% |
| 60%-70% | 2346 | 1414 | 65% | 70% |
| 70%-80% | 1973 | 1302 | 75% | 80% |
| 80%-90% | 3942 | 1706 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2233 | 10632 | 0.1566 | 0.1589 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2281 (2233 with decision logging, v16+)
- Markets with a signal: 781
- Alerts attempted: 349 · delivered: 343 · delivery failed: 6
- Simulated fills (quote available, size not verified): 106
- Expired alerts: 237 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 312 markets, would have won 202, +161.76 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 162 markets, would have won 125, +396.01 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 310/343 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2295 · valid comparisons: 2165
- Missing/untrusted: 44 sampling gaps (>6s hole or <20 samples), 78 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.74, typical gap $5.83, worst $109.38
- Coinbase would have named the wrong winner: 77/2165 (3.6%)
- Rounds settling within $10 of the target: 277, wrong winner 72 (26%)
- Rounds settling within $25 of the target: 691, wrong winner 77 (11%)
- Rounds settling within $50 of the target: 1185, wrong winner 77 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 343 (goal: 300)
- Simulated paper trades: 106 · no-trade (expired/unconfirmed): 237
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 44/106 = 42% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -140.99 at $10 a trade · max drawdown: -208.79

## Ticket speed (measured, not assumed)

- Tickets: 349
- Coinbase trade -> we received it: median 995 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1573 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 176/343 | 167 | 0 | +37.52 |
| 10s | 166/343 | 177 | 0 | +12.85 |
| 20s | 147/343 | 196 | 0 | -11.01 |
| 30s | 106/343 | 237 | 0 | -140.99 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 209 · loops: 344786 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

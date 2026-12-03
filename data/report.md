# polybot report

Updated 2026-12-03 04:04 UTC | 10456 checkpoints logged | 10103 graded | 2130 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2082 settled rounds observed · 331 alerts (325 delivered) · **104 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 75/2029 valid rounds (3.7%) where Coinbase points at the wrong winner · missing 112
2. **Model vs market accuracy (Brier, lower is better):** model 0.1569 vs market 0.1588 on 2082 rounds -> model sharper
3. **Simulated profit after fees:** -150.13 on 104 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.65 to +0.77
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 104 trades at the live 0.11 coefficient -159.03 · zero fee -93.85. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 163/325 · 10s 153/325 · 20s 137/325 · 30s 104/325
5. **Max drawdown:** -207.79
6. **Loop health and missing data:** 195 runs, stalls over 5s 20/321686 loops, longest BTC price gap 21.8s · checks with no market quote 258/10184 (book fallback used 4183) · bad close samples 42 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 104/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 104/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 192/325 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 104 tickets at every delay (right 43/104): 5s -166.12 · 10s -168.21 · 20s -162.96 · 30s -150.13. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 59, of which right 38/59. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1953 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1950 | 67.2% | 65.8% | +0.014 | -0.006 to +0.034 | $+274.99 | NO EDGE |
| Lean (bet the side BTC is on now) | 1953 | 67.4% | 68.1% | -0.007 | -0.027 to +0.013 | $-133.17 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1034 | 45.4% | 39.8% | +0.056 | +0.029 to +0.083 | $+575.14 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 445 | 62.7% | 51.4% | +0.113 | +0.068 to +0.157 | $+501.87 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2090 -> **model is sharper**

## 3:30 left (2040 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2031 | 65.9% | 64.6% | +0.013 | -0.005 to +0.032 | $+272.99 | NO EDGE |
| Lean (bet the side BTC is on now) | 2037 | 72.2% | 72.2% | +0.000 | -0.018 to +0.019 | $+7.94 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1205 | 36.8% | 33.4% | +0.033 | +0.009 to +0.057 | $+401.90 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 221 | 56.1% | 50.7% | +0.054 | -0.010 to +0.118 | $+119.34 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1845 vs market 0.1860 -> **model is sharper**

## 3:00 left (2045 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2027 | 66.9% | 63.8% | +0.031 | +0.013 to +0.049 | $+629.46 | PASSES |
| Lean (bet the side BTC is on now) | 2030 | 75.6% | 75.6% | +0.000 | -0.017 to +0.018 | $+7.83 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1323 | 32.2% | 29.1% | +0.031 | +0.010 to +0.052 | $+406.01 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 104 | 86.5% | 71.9% | +0.146 | +0.080 to +0.213 | $+152.04 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1646 vs market 0.1661 -> **model is sharper**

## 2:00 left (2048 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1906 | 60.0% | 58.7% | +0.013 | -0.003 to +0.030 | $+255.08 | NO EDGE |
| Lean (bet the side BTC is on now) | 1864 | 81.3% | 80.6% | +0.007 | -0.009 to +0.024 | $+139.30 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1556 | 20.9% | 19.5% | +0.013 | -0.003 to +0.030 | $+208.86 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 57 | 86.0% | 72.4% | +0.136 | +0.044 to +0.228 | $+77.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1306 vs market 0.1293 -> **market is sharper**

## 1:00 left (2017 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1491 | 48.5% | 45.8% | +0.027 | +0.011 to +0.043 | $+398.98 | PASSES |
| Lean (bet the side BTC is on now) | 1224 | 84.8% | 81.3% | +0.035 | +0.016 to +0.055 | $+434.11 | PASSES |
| Edge (model beats the ask by 3c+) | 1808 | 14.2% | 11.5% | +0.027 | +0.015 to +0.039 | $+488.05 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0888 vs market 0.0929 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2130, bias $-0.02, sd $0.35 (set BASIS_SD near 0)
- spot at open: n=2129, bias $-5.46, sd $21.86 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2350 | 1189 | 55% | 56% |
| 60%-70% | 2187 | 1308 | 65% | 69% |
| 70%-80% | 1846 | 1220 | 75% | 80% |
| 80%-90% | 3709 | 1588 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2082 | 9923 | 0.1569 | 0.1588 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2130 (2082 with decision logging, v16+)
- Markets with a signal: 738
- Alerts attempted: 331 · delivered: 325 · delivery failed: 6
- Simulated fills (quote available, size not verified): 104
- Expired alerts: 221 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 295 markets, would have won 192, +161.31 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 154 markets, would have won 118, +361.35 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 292/325 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2141 · valid comparisons: 2029
- Missing/untrusted: 42 sampling gaps (>6s hole or <20 samples), 70 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.56, typical gap $5.09, worst $23.86
- Coinbase would have named the wrong winner: 75/2029 (3.7%)
- Rounds settling within $10 of the target: 273, wrong winner 70 (26%)
- Rounds settling within $25 of the target: 680, wrong winner 75 (11%)
- Rounds settling within $50 of the target: 1161, wrong winner 75 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 325 (goal: 300)
- Simulated paper trades: 104 · no-trade (expired/unconfirmed): 221
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 43/104 = 41% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -150.13 at $10 a trade · max drawdown: -207.79

## Ticket speed (measured, not assumed)

- Tickets: 331
- Coinbase trade -> we received it: median 1005 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 278)
- Decision -> Discord accepted: median 1569 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 163/325 | 162 | 0 | -4.99 |
| 10s | 153/325 | 172 | 0 | -29.66 |
| 20s | 137/325 | 188 | 0 | -55.39 |
| 30s | 104/325 | 221 | 0 | -150.13 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 195 · loops: 321686 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

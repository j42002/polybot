# polybot report

Updated 2026-12-04 13:17 UTC | 12288 checkpoints logged | 11840 graded | 2506 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2458 settled rounds observed · 378 alerts (372 delivered) · **111 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 79/2377 valid rounds (3.3%) where Coinbase points at the wrong winner · missing 149
2. **Model vs market accuracy (Brier, lower is better):** model 0.1560 vs market 0.1588 on 2458 rounds -> model sharper
3. **Simulated profit after fees:** -134.60 on 111 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.36 to +0.94
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 111 trades at the live 0.11 coefficient -144.06 · zero fee -74.75. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 188/372 · 10s 178/372 · 20s 154/372 · 30s 111/372
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 230 runs, stalls over 5s 20/379436 loops, longest BTC price gap 21.8s · checks with no market quote 350/12016 (book fallback used 4897) · bad close samples 49 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 111/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 111/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 222/372 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 111 tickets at every delay (right 47/111): 5s -152.17 · 10s -154.26 · 20s -143.91 · 30s -134.60. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 77, of which right 52/77. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2255 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2243 | 66.7% | 65.7% | +0.010 | -0.009 to +0.029 | $+222.91 | NO EDGE |
| Lean (bet the side BTC is on now) | 2246 | 67.7% | 67.9% | -0.003 | -0.022 to +0.016 | $-59.69 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1178 | 45.2% | 39.2% | +0.060 | +0.035 to +0.086 | $+710.20 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 492 | 62.4% | 51.2% | +0.112 | +0.070 to +0.154 | $+551.22 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2098 -> **model is sharper**

## 3:30 left (2392 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2371 | 65.7% | 64.4% | +0.013 | -0.005 to +0.030 | $+301.11 | NO EDGE |
| Lean (bet the side BTC is on now) | 2377 | 72.6% | 71.9% | +0.007 | -0.011 to +0.024 | $+155.03 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1397 | 37.4% | 33.3% | +0.041 | +0.019 to +0.063 | $+571.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 263 | 59.3% | 50.9% | +0.084 | +0.026 to +0.143 | $+221.84 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1846 vs market 0.1880 -> **model is sharper**

## 3:00 left (2410 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2378 | 67.2% | 64.0% | +0.032 | +0.016 to +0.048 | $+758.05 | PASSES |
| Lean (bet the side BTC is on now) | 2381 | 75.9% | 75.5% | +0.004 | -0.012 to +0.021 | $+103.63 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1547 | 31.6% | 28.7% | +0.029 | +0.010 to +0.049 | $+449.78 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 108 | 86.1% | 72.1% | +0.140 | +0.073 to +0.207 | $+151.15 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1649 vs market 0.1660 -> **model is sharper**

## 2:00 left (2410 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2231 | 60.9% | 59.5% | +0.014 | -0.001 to +0.029 | $+309.01 | NO EDGE |
| Lean (bet the side BTC is on now) | 2186 | 81.6% | 80.5% | +0.011 | -0.005 to +0.026 | $+236.42 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1826 | 20.9% | 19.5% | +0.014 | -0.001 to +0.029 | $+249.74 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 66 | 87.9% | 72.5% | +0.154 | +0.073 to +0.234 | $+101.32 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1298 vs market 0.1290 -> **market is sharper**

## 1:00 left (2373 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1737 | 48.9% | 46.0% | +0.029 | +0.015 to +0.044 | $+506.10 | PASSES |
| Lean (bet the side BTC is on now) | 1424 | 85.7% | 81.3% | +0.044 | +0.026 to +0.062 | $+626.11 | PASSES |
| Edge (model beats the ask by 3c+) | 2115 | 14.3% | 11.5% | +0.028 | +0.017 to +0.039 | $+592.14 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0854 vs market 0.0906 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2501, bias $-0.01, sd $0.33 (set BASIS_SD near 0)
- spot at open: n=2500, bias $-4.73, sd $30.58 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2797 | 1429 | 55% | 57% |
| 60%-70% | 2589 | 1560 | 65% | 70% |
| 70%-80% | 2145 | 1424 | 75% | 81% |
| 80%-90% | 4298 | 1882 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2458 | 11660 | 0.156 | 0.1588 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2506 (2458 with decision logging, v16+)
- Markets with a signal: 837
- Alerts attempted: 378 · delivered: 372 · delivery failed: 6
- Simulated fills (quote available, size not verified): 111
- Expired alerts: 261 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 334 markets, would have won 220, +207.80 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 169 markets, would have won 131, +422.10 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 338/372 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2526 · valid comparisons: 2377
- Missing/untrusted: 49 sampling gaps (>6s hole or <20 samples), 92 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.58, typical gap $5.79, worst $109.38
- Coinbase would have named the wrong winner: 79/2377 (3.3%)
- Rounds settling within $10 of the target: 289, wrong winner 74 (26%)
- Rounds settling within $25 of the target: 713, wrong winner 79 (11%)
- Rounds settling within $50 of the target: 1226, wrong winner 79 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 372 (goal: 300)
- Simulated paper trades: 111 · no-trade (expired/unconfirmed): 261
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 47/111 = 42% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -134.60 at $10 a trade · max drawdown: -208.79

## Ticket speed (measured, not assumed)

- Tickets: 378
- Coinbase trade -> we received it: median 988 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 278)
- Decision -> Discord accepted: median 1576 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 188/372 | 184 | 0 | +125.67 |
| 10s | 178/372 | 194 | 0 | +101.00 |
| 20s | 154/372 | 218 | 0 | +26.87 |
| 30s | 111/372 | 261 | 0 | -134.60 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 230 · loops: 379436 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

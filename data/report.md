# polybot report

Updated 2026-12-04 12:20 UTC | 12237 checkpoints logged | 11791 graded | 2496 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2448 settled rounds observed · 375 alerts (369 delivered) · **110 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 78/2368 valid rounds (3.3%) where Coinbase points at the wrong winner · missing 147
2. **Model vs market accuracy (Brier, lower is better):** model 0.1559 vs market 0.1586 on 2448 rounds -> model sharper
3. **Simulated profit after fees:** -124.17 on 110 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -3.29 to +1.04
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 110 trades at the live 0.11 coefficient -133.57 · zero fee -64.75. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 186/369 · 10s 176/369 · 20s 153/369 · 30s 110/369
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 229 runs, stalls over 5s 20/377786 loops, longest BTC price gap 21.8s · checks with no market quote 350/11965 (book fallback used 4871) · bad close samples 49 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 110/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 110/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 220/368 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 110 tickets at every delay (right 47/110): 5s -141.68 · 10s -143.77 · 20s -133.48 · 30s -124.17. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 76, of which right 51/76. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2246 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2234 | 66.7% | 65.7% | +0.009 | -0.010 to +0.028 | $+203.87 | NO EDGE |
| Lean (bet the side BTC is on now) | 2237 | 67.6% | 67.9% | -0.003 | -0.022 to +0.016 | $-69.03 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1175 | 45.2% | 39.2% | +0.060 | +0.034 to +0.085 | $+700.44 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 491 | 62.3% | 51.2% | +0.111 | +0.069 to +0.154 | $+546.96 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2098 -> **model is sharper**

## 3:30 left (2382 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2361 | 65.7% | 64.4% | +0.013 | -0.005 to +0.030 | $+304.19 | NO EDGE |
| Lean (bet the side BTC is on now) | 2367 | 72.6% | 72.0% | +0.007 | -0.011 to +0.024 | $+159.20 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1388 | 37.4% | 33.3% | +0.041 | +0.019 to +0.064 | $+573.37 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 259 | 59.5% | 50.8% | +0.086 | +0.027 to +0.145 | $+223.16 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1880 -> **model is sharper**

## 3:00 left (2400 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2368 | 67.2% | 64.1% | +0.032 | +0.015 to +0.048 | $+751.14 | PASSES |
| Lean (bet the side BTC is on now) | 2371 | 76.0% | 75.5% | +0.004 | -0.012 to +0.021 | $+103.21 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1541 | 31.6% | 28.7% | +0.029 | +0.009 to +0.049 | $+445.80 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 108 | 86.1% | 72.1% | +0.140 | +0.073 to +0.207 | $+151.15 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1649 vs market 0.1658 -> **model is sharper**

## 2:00 left (2400 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2221 | 60.9% | 59.5% | +0.015 | -0.001 to +0.030 | $+322.14 | NO EDGE |
| Lean (bet the side BTC is on now) | 2176 | 81.6% | 80.5% | +0.011 | -0.004 to +0.026 | $+237.62 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1817 | 20.9% | 19.5% | +0.014 | -0.001 to +0.029 | $+252.15 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 66 | 87.9% | 72.5% | +0.154 | +0.073 to +0.234 | $+101.32 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1297 vs market 0.1289 -> **market is sharper**

## 1:00 left (2363 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1730 | 49.0% | 46.0% | +0.030 | +0.016 to +0.045 | $+519.89 | PASSES |
| Lean (bet the side BTC is on now) | 1418 | 85.8% | 81.4% | +0.044 | +0.026 to +0.062 | $+623.51 | PASSES |
| Edge (model beats the ask by 3c+) | 2106 | 14.2% | 11.5% | +0.027 | +0.017 to +0.038 | $+578.18 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0851 vs market 0.0900 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2491, bias $-0.01, sd $0.33 (set BASIS_SD near 0)
- spot at open: n=2490, bias $-4.70, sd $30.60 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2783 | 1421 | 55% | 57% |
| 60%-70% | 2579 | 1552 | 65% | 70% |
| 70%-80% | 2134 | 1417 | 75% | 81% |
| 80%-90% | 4284 | 1873 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2448 | 11611 | 0.1559 | 0.1586 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2496 (2448 with decision logging, v16+)
- Markets with a signal: 832
- Alerts attempted: 375 · delivered: 369 · delivery failed: 6
- Simulated fills (quote available, size not verified): 110
- Expired alerts: 259 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 333 markets, would have won 219, +204.32 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 169 markets, would have won 131, +422.10 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 335/369 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2515 · valid comparisons: 2368
- Missing/untrusted: 49 sampling gaps (>6s hole or <20 samples), 90 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.58, typical gap $5.80, worst $109.38
- Coinbase would have named the wrong winner: 78/2368 (3.3%)
- Rounds settling within $10 of the target: 288, wrong winner 73 (25%)
- Rounds settling within $25 of the target: 712, wrong winner 78 (11%)
- Rounds settling within $50 of the target: 1224, wrong winner 78 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 368 (goal: 300)
- Simulated paper trades: 110 · no-trade (expired/unconfirmed): 258
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 47/110 = 43% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -124.17 at $10 a trade · max drawdown: -208.79

## Ticket speed (measured, not assumed)

- Tickets: 375
- Coinbase trade -> we received it: median 990 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 278)
- Decision -> Discord accepted: median 1574 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 186/368 | 182 | 0 | +127.02 |
| 10s | 176/368 | 192 | 0 | +102.35 |
| 20s | 153/368 | 215 | 0 | +37.30 |
| 30s | 110/368 | 258 | 0 | -124.17 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 229 · loops: 377786 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

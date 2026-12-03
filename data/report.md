# polybot report

Updated 2026-12-03 11:39 UTC | 10874 checkpoints logged | 10511 graded | 2216 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2168 settled rounds observed · 341 alerts (335 delivered) · **105 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 77/2107 valid rounds (3.7%) where Coinbase points at the wrong winner · missing 122
2. **Model vs market accuracy (Brier, lower is better):** model 0.1566 vs market 0.1587 on 2168 rounds -> model sharper
3. **Simulated profit after fees:** -160.66 on 105 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.73 to +0.67
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 105 trades at the live 0.11 coefficient -169.65 · zero fee -103.85. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 171/335 · 10s 161/335 · 20s 143/335 · 30s 105/335
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 203 runs, stalls over 5s 20/334886 loops, longest BTC price gap 21.8s · checks with no market quote 268/10602 (book fallback used 4373) · bad close samples 43 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 105/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 105/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 196/335 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 105 tickets at every delay (right 43/105): 5s -176.69 · 10s -178.78 · 20s -173.53 · 30s -160.66. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 66, of which right 41/66. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2028 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2019 | 67.1% | 65.8% | +0.013 | -0.007 to +0.033 | $+259.01 | NO EDGE |
| Lean (bet the side BTC is on now) | 2022 | 67.5% | 68.0% | -0.006 | -0.025 to +0.014 | $-111.23 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1069 | 45.4% | 39.6% | +0.058 | +0.031 to +0.084 | $+614.84 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 459 | 62.3% | 51.3% | +0.110 | +0.066 to +0.154 | $+503.64 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2096 -> **model is sharper**

## 3:30 left (2124 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2108 | 65.9% | 64.6% | +0.014 | -0.005 to +0.032 | $+291.97 | NO EDGE |
| Lean (bet the side BTC is on now) | 2114 | 72.3% | 72.1% | +0.003 | -0.016 to +0.021 | $+56.47 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1249 | 36.7% | 33.3% | +0.033 | +0.010 to +0.057 | $+415.36 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 233 | 56.2% | 50.6% | +0.056 | -0.007 to +0.119 | $+129.99 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1848 vs market 0.1866 -> **model is sharper**

## 3:00 left (2130 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2104 | 67.1% | 64.0% | +0.031 | +0.013 to +0.048 | $+646.92 | PASSES |
| Lean (bet the side BTC is on now) | 2107 | 75.7% | 75.6% | +0.002 | -0.016 to +0.019 | $+31.78 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1381 | 32.2% | 29.1% | +0.031 | +0.010 to +0.051 | $+424.26 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 105 | 85.7% | 72.0% | +0.137 | +0.068 to +0.205 | $+143.70 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1646 vs market 0.1659 -> **model is sharper**

## 2:00 left (2131 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1977 | 60.3% | 59.0% | +0.013 | -0.003 to +0.029 | $+261.38 | NO EDGE |
| Lean (bet the side BTC is on now) | 1934 | 81.3% | 80.5% | +0.008 | -0.008 to +0.024 | $+156.90 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1614 | 20.9% | 19.5% | +0.015 | -0.001 to +0.031 | $+238.54 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 58 | 86.2% | 72.6% | +0.136 | +0.046 to +0.227 | $+79.05 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1299 vs market 0.1291 -> **market is sharper**

## 1:00 left (2098 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1540 | 48.7% | 46.1% | +0.026 | +0.011 to +0.042 | $+405.23 | PASSES |
| Lean (bet the side BTC is on now) | 1266 | 84.8% | 81.5% | +0.034 | +0.015 to +0.053 | $+427.36 | PASSES |
| Edge (model beats the ask by 3c+) | 1874 | 14.0% | 11.4% | +0.026 | +0.014 to +0.037 | $+483.95 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0883 vs market 0.0915 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2216, bias $-0.02, sd $0.35 (set BASIS_SD near 0)
- spot at open: n=2215, bias $-5.63, sd $23.83 (set BASIS_SD near 24)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2462 | 1247 | 55% | 56% |
| 60%-70% | 2285 | 1372 | 65% | 69% |
| 70%-80% | 1908 | 1260 | 75% | 80% |
| 80%-90% | 3845 | 1656 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2168 | 10331 | 0.1566 | 0.1587 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2216 (2168 with decision logging, v16+)
- Markets with a signal: 765
- Alerts attempted: 341 · delivered: 335 · delivery failed: 6
- Simulated fills (quote available, size not verified): 105
- Expired alerts: 230 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 306 markets, would have won 197, +147.65 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 160 markets, would have won 123, +384.56 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 302/335 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2229 · valid comparisons: 2107
- Missing/untrusted: 43 sampling gaps (>6s hole or <20 samples), 75 not settled yet, 4 without a published settlement price
- Coinbase minus settlement: bias $-4.74, typical gap $5.83, worst $109.38
- Coinbase would have named the wrong winner: 77/2107 (3.7%)
- Rounds settling within $10 of the target: 276, wrong winner 72 (26%)
- Rounds settling within $25 of the target: 688, wrong winner 77 (11%)
- Rounds settling within $50 of the target: 1176, wrong winner 77 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 335 (goal: 300)
- Simulated paper trades: 105 · no-trade (expired/unconfirmed): 230
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 43/105 = 41% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -160.66 at $10 a trade · max drawdown: -208.79

## Ticket speed (measured, not assumed)

- Tickets: 341
- Coinbase trade -> we received it: median 1001 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1569 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 171/335 | 164 | 0 | -21.01 |
| 10s | 161/335 | 174 | 0 | -45.68 |
| 20s | 143/335 | 192 | 0 | -68.10 |
| 30s | 105/335 | 230 | 0 | -160.66 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 203 · loops: 334886 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

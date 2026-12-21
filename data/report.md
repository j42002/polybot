# polybot report

Updated 2026-12-21 16:46 UTC | 34316 checkpoints logged | 31515 graded | 6976 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6928 settled rounds observed · 921 alerts (902 delivered) · **235 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 146/6615 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 669
2. **Model vs market accuracy (Brier, lower is better):** model 0.1538 vs market 0.1574 on 6928 rounds -> model sharper
3. **Simulated profit after fees:** -237.19 on 235 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.53 to +0.52
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 235 trades at the live 0.11 coefficient -257.35 · zero fee -109.56. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 443/902 · 10s 393/902 · 20s 330/902 · 30s 235/902
5. **Max drawdown:** -285.32
6. **Loop health and missing data:** 663 runs, stalls over 5s 65/1093767 loops, longest BTC price gap 1162.7s · checks with no market quote 2687/34044 (book fallback used 11713) · bad close samples 152 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 235/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 235/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 555/901 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 235 tickets at every delay (right 99/235): 5s -331.03 · 10s -336.71 · 20s -322.83 · 30s -237.19. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 208, of which right 142/208. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5799 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5753 | 66.0% | 65.4% | +0.005 | -0.007 to +0.017 | $+304.43 | NO EDGE |
| Lean (bet the side BTC is on now) | 5762 | 67.9% | 67.7% | +0.003 | -0.009 to +0.015 | $+169.75 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2858 | 44.6% | 38.2% | +0.064 | +0.048 to +0.081 | $+1835.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1113 | 63.5% | 50.6% | +0.129 | +0.101 to +0.157 | $+1437.88 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2096 -> **model is sharper**

## 3:30 left (6142 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6082 | 65.9% | 64.5% | +0.015 | +0.004 to +0.026 | $+893.58 | PASSES |
| Lean (bet the side BTC is on now) | 6095 | 72.6% | 71.9% | +0.008 | -0.003 to +0.018 | $+460.36 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3475 | 37.6% | 32.8% | +0.047 | +0.033 to +0.061 | $+1646.61 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 666 | 63.5% | 51.1% | +0.124 | +0.089 to +0.160 | $+828.15 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1883 -> **model is sharper**

## 3:00 left (6262 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6174 | 66.0% | 63.6% | +0.024 | +0.014 to +0.034 | $+1488.58 | PASSES |
| Lean (bet the side BTC is on now) | 6189 | 75.8% | 75.2% | +0.006 | -0.004 to +0.016 | $+388.11 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3922 | 31.8% | 28.1% | +0.037 | +0.025 to +0.050 | $+1459.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 223 | 84.3% | 72.3% | +0.120 | +0.072 to +0.169 | $+268.63 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1682 -> **model is sharper**

## 2:00 left (6693 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6259 | 62.1% | 59.5% | +0.026 | +0.017 to +0.035 | $+1630.14 | PASSES |
| Lean (bet the side BTC is on now) | 6174 | 82.3% | 80.0% | +0.023 | +0.014 to +0.032 | $+1405.10 | PASSES |
| Edge (model beats the ask by 3c+) | 4991 | 21.8% | 19.8% | +0.020 | +0.011 to +0.029 | $+995.70 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 194 | 91.2% | 72.5% | +0.187 | +0.147 to +0.228 | $+363.67 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1286 vs market 0.1289 -> **model is sharper**

## 1:00 left (6619 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4963 | 49.6% | 46.6% | +0.031 | +0.022 to +0.039 | $+1522.55 | PASSES |
| Lean (bet the side BTC is on now) | 4141 | 86.6% | 81.6% | +0.050 | +0.039 to +0.060 | $+2051.62 | PASSES |
| Edge (model beats the ask by 3c+) | 5820 | 14.9% | 11.9% | +0.030 | +0.023 to +0.036 | $+1737.18 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0827 vs market 0.0893 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6942, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6940, bias $-1.45, sd $35.06 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7671 | 3932 | 55% | 57% |
| 60%-70% | 7012 | 4278 | 65% | 70% |
| 70%-80% | 5605 | 3825 | 75% | 83% |
| 80%-90% | 11216 | 5169 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6928 | 31335 | 0.1538 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6976 (6928 with decision logging, v16+)
- Markets with a signal: 2007
- Alerts attempted: 921 · delivered: 902 · delivery failed: 19
- Simulated fills (quote available, size not verified): 235
- Expired alerts: 667 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 817 markets, would have won 563, +786.99 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 367 markets, would have won 293, +979.95 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 38 markets, would have won 28, +40.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 851/902 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7284 · valid comparisons: 6615
- Missing/untrusted: 152 sampling gaps (>6s hole or <20 samples), 479 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.81, typical gap $16.59, worst $559.71
- Coinbase would have named the wrong winner: 146/6615 (2.2%)
- Rounds settling within $10 of the target: 779, wrong winner 135 (17%)
- Rounds settling within $25 of the target: 1915, wrong winner 142 (7%)
- Rounds settling within $50 of the target: 3349, wrong winner 142 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 901 (goal: 300)
- Simulated paper trades: 235 · no-trade (expired/unconfirmed): 666
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 99/235 = 42% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -237.19 at $10 a trade · max drawdown: -285.32

## Ticket speed (measured, not assumed)

- Tickets: 921
- Coinbase trade -> we received it: median 997 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 385)
- Decision -> Discord accepted: median 1622 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 443/901 | 458 | 0 | +502.82 |
| 10s | 393/901 | 508 | 0 | +393.66 |
| 20s | 330/901 | 571 | 0 | +97.80 |
| 30s | 235/901 | 666 | 0 | -237.19 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 663 · loops: 1093767 · loops over 5s: 65 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

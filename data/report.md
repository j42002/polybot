# polybot report

Updated 2026-12-20 20:16 UTC | 33219 checkpoints logged | 30544 graded | 6751 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6703 settled rounds observed · 893 alerts (874 delivered) · **230 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 141/6402 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 651
2. **Model vs market accuracy (Brier, lower is better):** model 0.1538 vs market 0.1573 on 6703 rounds -> model sharper
3. **Simulated profit after fees:** -214.99 on 230 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.48 to +0.62
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 230 trades at the live 0.11 coefficient -234.79 · zero fee -89.64. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 435/874 · 10s 388/874 · 20s 325/874 · 30s 230/874
5. **Max drawdown:** -272.47
6. **Loop health and missing data:** 642 runs, stalls over 5s 65/1059118 loops, longest BTC price gap 1162.7s · checks with no market quote 2561/32947 (book fallback used 11366) · bad close samples 149 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 230/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 230/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 537/873 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 230 tickets at every delay (right 97/230): 5s -308.85 · 10s -314.49 · 20s -300.63 · 30s -214.99. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 205, of which right 141/205. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5626 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5581 | 65.8% | 65.5% | +0.003 | -0.009 to +0.015 | $+167.96 | NO EDGE |
| Lean (bet the side BTC is on now) | 5589 | 67.9% | 67.7% | +0.002 | -0.010 to +0.014 | $+91.17 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2763 | 44.3% | 38.1% | +0.062 | +0.045 to +0.078 | $+1705.69 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1070 | 63.3% | 50.6% | +0.127 | +0.099 to +0.155 | $+1360.39 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2093 -> **model is sharper**

## 3:30 left (5962 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5902 | 65.8% | 64.5% | +0.013 | +0.002 to +0.024 | $+767.54 | PASSES |
| Lean (bet the side BTC is on now) | 5915 | 72.7% | 71.9% | +0.008 | -0.003 to +0.019 | $+449.53 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3383 | 37.5% | 32.8% | +0.047 | +0.033 to +0.061 | $+1595.24 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 648 | 63.6% | 51.1% | +0.124 | +0.088 to +0.161 | $+806.67 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1883 -> **model is sharper**

## 3:00 left (6075 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5988 | 66.1% | 63.7% | +0.024 | +0.014 to +0.035 | $+1448.84 | PASSES |
| Lean (bet the side BTC is on now) | 6002 | 75.8% | 75.3% | +0.004 | -0.006 to +0.015 | $+257.00 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3803 | 31.7% | 27.9% | +0.038 | +0.026 to +0.051 | $+1447.53 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 218 | 84.4% | 72.2% | +0.122 | +0.073 to +0.171 | $+265.96 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1683 -> **model is sharper**

## 2:00 left (6475 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6050 | 62.0% | 59.5% | +0.026 | +0.017 to +0.035 | $+1551.14 | PASSES |
| Lean (bet the side BTC is on now) | 5965 | 82.2% | 80.0% | +0.022 | +0.013 to +0.032 | $+1331.18 | PASSES |
| Edge (model beats the ask by 3c+) | 4842 | 21.8% | 19.7% | +0.021 | +0.012 to +0.030 | $+1011.11 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 184 | 91.3% | 72.5% | +0.188 | +0.146 to +0.229 | $+345.14 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1283 vs market 0.1288 -> **model is sharper**

## 1:00 left (6406 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4798 | 49.6% | 46.6% | +0.030 | +0.021 to +0.039 | $+1441.84 | PASSES |
| Lean (bet the side BTC is on now) | 4003 | 86.6% | 81.7% | +0.050 | +0.039 to +0.060 | $+1982.57 | PASSES |
| Edge (model beats the ask by 3c+) | 5635 | 14.8% | 11.9% | +0.029 | +0.023 to +0.036 | $+1650.23 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0825 vs market 0.0887 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6717, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6715, bias $-1.48, sd $35.51 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7398 | 3804 | 55% | 57% |
| 60%-70% | 6806 | 4139 | 65% | 70% |
| 70%-80% | 5425 | 3700 | 75% | 83% |
| 80%-90% | 10904 | 5014 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6703 | 30364 | 0.1538 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6751 (6703 with decision logging, v16+)
- Markets with a signal: 1937
- Alerts attempted: 893 · delivered: 874 · delivery failed: 19
- Simulated fills (quote available, size not verified): 230
- Expired alerts: 644 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 788 markets, would have won 543, +761.73 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 349 markets, would have won 278, +929.01 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 37 markets, would have won 27, +37.01 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 823/874 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7053 · valid comparisons: 6402
- Missing/untrusted: 149 sampling gaps (>6s hole or <20 samples), 464 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.84, typical gap $16.86, worst $559.71
- Coinbase would have named the wrong winner: 141/6402 (2.2%)
- Rounds settling within $10 of the target: 753, wrong winner 130 (17%)
- Rounds settling within $25 of the target: 1844, wrong winner 137 (7%)
- Rounds settling within $50 of the target: 3225, wrong winner 137 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 873 (goal: 300)
- Simulated paper trades: 230 · no-trade (expired/unconfirmed): 643
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 97/230 = 42% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -214.99 at $10 a trade · max drawdown: -272.47

## Ticket speed (measured, not assumed)

- Tickets: 893
- Coinbase trade -> we received it: median 995 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 67 ms (worst 385)
- Decision -> Discord accepted: median 1621 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 435/873 | 438 | 0 | +530.98 |
| 10s | 388/873 | 485 | 0 | +415.88 |
| 20s | 325/873 | 548 | 0 | +120.00 |
| 30s | 230/873 | 643 | 0 | -214.99 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 642 · loops: 1059118 · loops over 5s: 65 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

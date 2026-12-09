# polybot report

Updated 2026-12-09 08:58 UTC | 18555 checkpoints logged | 17872 graded | 3781 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3733 settled rounds observed · 555 alerts (548 delivered) · **146 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 91/3566 valid rounds (2.6%) where Coinbase points at the wrong winner · missing 300
2. **Model vs market accuracy (Brier, lower is better):** model 0.1540 vs market 0.1577 on 3733 rounds -> model sharper
3. **Simulated profit after fees:** -167.23 on 146 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.06 to +0.77
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 146 trades at the live 0.11 coefficient -179.78 · zero fee -87.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 254/548 · 10s 236/548 · 20s 200/548 · 30s 146/548
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 352 runs, stalls over 5s 32/580712 loops, longest BTC price gap 21.8s · checks with no market quote 571/18283 (book fallback used 7003) · bad close samples 74 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 146/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 146/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 332/547 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 146 tickets at every delay (right 61/146): 5s -204.43 · 10s -210.89 · 20s -196.83 · 30s -167.23. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 108, of which right 76/108. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3409 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3372 | 66.8% | 65.6% | +0.012 | -0.003 to +0.028 | $+411.71 | NO EDGE |
| Lean (bet the side BTC is on now) | 3375 | 68.1% | 67.7% | +0.003 | -0.012 to +0.019 | $+107.47 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1715 | 44.8% | 38.0% | +0.068 | +0.047 to +0.089 | $+1166.36 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 675 | 63.3% | 50.6% | +0.127 | +0.091 to +0.163 | $+857.54 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2108 -> **model is sharper**

## 3:30 left (3613 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3565 | 66.5% | 64.6% | +0.019 | +0.005 to +0.033 | $+690.24 | PASSES |
| Lean (bet the side BTC is on now) | 3571 | 72.9% | 71.8% | +0.011 | -0.003 to +0.025 | $+384.88 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2081 | 37.2% | 32.8% | +0.044 | +0.026 to +0.062 | $+920.61 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 400 | 62.3% | 51.5% | +0.108 | +0.062 to +0.154 | $+431.04 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1824 vs market 0.1858 -> **model is sharper**

## 3:00 left (3637 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3571 | 66.9% | 64.0% | +0.029 | +0.016 to +0.042 | $+1033.27 | PASSES |
| Lean (bet the side BTC is on now) | 3575 | 75.9% | 75.4% | +0.005 | -0.009 to +0.018 | $+167.15 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2308 | 31.3% | 27.9% | +0.034 | +0.019 to +0.050 | $+793.44 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 142 | 87.3% | 72.2% | +0.151 | +0.095 to +0.207 | $+214.20 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1642 vs market 0.1665 -> **model is sharper**

## 2:00 left (3633 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3349 | 60.9% | 59.0% | +0.019 | +0.007 to +0.032 | $+649.66 | PASSES |
| Lean (bet the side BTC is on now) | 3283 | 82.2% | 80.2% | +0.019 | +0.007 to +0.031 | $+626.91 | PASSES |
| Edge (model beats the ask by 3c+) | 2742 | 20.8% | 19.2% | +0.016 | +0.004 to +0.028 | $+430.05 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 92 | 90.2% | 73.0% | +0.172 | +0.110 to +0.233 | $+158.00 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1274 vs market 0.1268 -> **market is sharper**

## 1:00 left (3580 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2630 | 49.5% | 46.0% | +0.035 | +0.024 to +0.047 | $+932.80 | PASSES |
| Lean (bet the side BTC is on now) | 2148 | 86.6% | 81.4% | +0.052 | +0.038 to +0.066 | $+1123.29 | PASSES |
| Edge (model beats the ask by 3c+) | 3155 | 14.7% | 11.7% | +0.030 | +0.021 to +0.039 | $+948.24 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0805 vs market 0.0879 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3750, bias $-0.01, sd $0.27 (set BASIS_SD near 0)
- spot at open: n=3749, bias $-4.30, sd $36.60 (set BASIS_SD near 37)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4392 | 2215 | 55% | 57% |
| 60%-70% | 3924 | 2375 | 65% | 70% |
| 70%-80% | 3188 | 2135 | 75% | 82% |
| 80%-90% | 6357 | 2830 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3733 | 17692 | 0.154 | 0.1577 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3781 (3733 with decision logging, v16+)
- Markets with a signal: 1188
- Alerts attempted: 555 · delivered: 548 · delivery failed: 7
- Simulated fills (quote available, size not verified): 146
- Expired alerts: 402 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 473 markets, would have won 322, +420.73 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 222 markets, would have won 177, +603.20 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 21 markets, would have won 14, +11.04 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 507/548 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3866 · valid comparisons: 3566
- Missing/untrusted: 74 sampling gaps (>6s hole or <20 samples), 194 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.60, typical gap $8.15, worst $359.05
- Coinbase would have named the wrong winner: 91/3566 (2.6%)
- Rounds settling within $10 of the target: 363, wrong winner 85 (23%)
- Rounds settling within $25 of the target: 917, wrong winner 91 (10%)
- Rounds settling within $50 of the target: 1632, wrong winner 91 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 547 (goal: 300)
- Simulated paper trades: 146 · no-trade (expired/unconfirmed): 401
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 61/146 = 42% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -167.23 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 555
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1584 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 254/547 | 293 | 0 | +252.62 |
| 10s | 236/547 | 311 | 0 | +199.85 |
| 20s | 200/547 | 347 | 0 | +32.07 |
| 30s | 146/547 | 401 | 0 | -167.23 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 352 · loops: 580712 · loops over 5s: 32 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

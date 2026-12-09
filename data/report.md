# polybot report

Updated 2026-12-09 21:19 UTC | 19233 checkpoints logged | 18525 graded | 3919 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3871 settled rounds observed · 580 alerts (572 delivered) · **149 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 94/3698 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 311
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1584 on 3871 rounds -> model sharper
3. **Simulated profit after fees:** -175.24 on 149 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.07 to +0.72
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 149 trades at the live 0.11 coefficient -188.08 · zero fee -94.07. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 262/572 · 10s 242/572 · 20s 205/572 · 30s 149/572
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 365 runs, stalls over 5s 33/602157 loops, longest BTC price gap 21.8s · checks with no market quote 596/18961 (book fallback used 7285) · bad close samples 76 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 149/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 149/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 348/571 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 149 tickets at every delay (right 62/149): 5s -211.19 · 10s -218.98 · 20s -204.84 · 30s -175.24. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 113, of which right 79/113. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3536 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3499 | 66.3% | 65.5% | +0.008 | -0.008 to +0.023 | $+265.82 | NO EDGE |
| Lean (bet the side BTC is on now) | 3502 | 67.8% | 67.6% | +0.002 | -0.013 to +0.017 | $+61.51 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1783 | 45.0% | 38.1% | +0.069 | +0.048 to +0.089 | $+1223.49 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 706 | 63.0% | 50.5% | +0.125 | +0.090 to +0.160 | $+881.88 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2045 vs market 0.2117 -> **model is sharper**

## 3:30 left (3745 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3697 | 66.5% | 64.5% | +0.020 | +0.006 to +0.034 | $+735.40 | PASSES |
| Lean (bet the side BTC is on now) | 3703 | 72.9% | 71.8% | +0.011 | -0.003 to +0.025 | $+419.26 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2152 | 37.7% | 32.8% | +0.049 | +0.031 to +0.067 | $+1056.86 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 413 | 62.7% | 51.3% | +0.114 | +0.069 to +0.159 | $+470.74 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1828 vs market 0.1871 -> **model is sharper**

## 3:00 left (3768 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3701 | 67.0% | 63.9% | +0.032 | +0.019 to +0.045 | $+1174.23 | PASSES |
| Lean (bet the side BTC is on now) | 3705 | 76.0% | 75.4% | +0.006 | -0.008 to +0.019 | $+208.21 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2394 | 31.6% | 28.0% | +0.036 | +0.020 to +0.051 | $+855.58 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 148 | 87.8% | 72.4% | +0.155 | +0.101 to +0.208 | $+228.90 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1647 vs market 0.1669 -> **model is sharper**

## 2:00 left (3766 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3477 | 61.3% | 59.1% | +0.022 | +0.011 to +0.034 | $+779.49 | PASSES |
| Lean (bet the side BTC is on now) | 3409 | 82.2% | 80.3% | +0.019 | +0.007 to +0.032 | $+663.81 | PASSES |
| Edge (model beats the ask by 3c+) | 2831 | 20.7% | 19.1% | +0.015 | +0.003 to +0.027 | $+436.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 94 | 90.4% | 73.1% | +0.174 | +0.113 to +0.234 | $+163.22 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1273 vs market 0.1266 -> **market is sharper**

## 1:00 left (3710 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2727 | 49.3% | 45.8% | +0.034 | +0.023 to +0.046 | $+939.07 | PASSES |
| Lean (bet the side BTC is on now) | 2230 | 86.6% | 81.3% | +0.053 | +0.039 to +0.067 | $+1175.89 | PASSES |
| Edge (model beats the ask by 3c+) | 3273 | 14.7% | 11.7% | +0.030 | +0.021 to +0.039 | $+983.80 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0808 vs market 0.0886 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3888, bias $-0.01, sd $0.26 (set BASIS_SD near 0)
- spot at open: n=3887, bias $-4.12, sd $36.51 (set BASIS_SD near 37)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4563 | 2301 | 55% | 57% |
| 60%-70% | 4090 | 2477 | 65% | 70% |
| 70%-80% | 3309 | 2215 | 75% | 82% |
| 80%-90% | 6552 | 2923 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3871 | 18345 | 0.1544 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3919 (3871 with decision logging, v16+)
- Markets with a signal: 1235
- Alerts attempted: 580 · delivered: 572 · delivery failed: 8
- Simulated fills (quote available, size not verified): 149
- Expired alerts: 423 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 491 markets, would have won 335, +439.95 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 230 markets, would have won 183, +625.45 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 21 markets, would have won 14, +11.04 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 530/572 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4009 · valid comparisons: 3698
- Missing/untrusted: 76 sampling gaps (>6s hole or <20 samples), 203 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.39, typical gap $8.13, worst $359.05
- Coinbase would have named the wrong winner: 94/3698 (2.5%)
- Rounds settling within $10 of the target: 377, wrong winner 88 (23%)
- Rounds settling within $25 of the target: 948, wrong winner 94 (10%)
- Rounds settling within $50 of the target: 1687, wrong winner 94 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 571 (goal: 300)
- Simulated paper trades: 149 · no-trade (expired/unconfirmed): 422
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 62/149 = 42% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -175.24 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 580
- Coinbase trade -> we received it: median 987 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1594 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 262/571 | 309 | 0 | +271.07 |
| 10s | 242/571 | 329 | 0 | +209.52 |
| 20s | 205/571 | 366 | 0 | +26.76 |
| 30s | 149/571 | 422 | 0 | -175.24 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 365 · loops: 602157 · loops over 5s: 33 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

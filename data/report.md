# polybot report

Updated 2026-12-09 09:55 UTC | 18609 checkpoints logged | 17921 graded | 3792 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3744 settled rounds observed · 556 alerts (549 delivered) · **146 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 92/3576 valid rounds (2.6%) where Coinbase points at the wrong winner · missing 301
2. **Model vs market accuracy (Brier, lower is better):** model 0.1540 vs market 0.1578 on 3744 rounds -> model sharper
3. **Simulated profit after fees:** -167.23 on 146 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.06 to +0.77
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 146 trades at the live 0.11 coefficient -179.78 · zero fee -87.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 254/549 · 10s 236/549 · 20s 200/549 · 30s 146/549
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 353 runs, stalls over 5s 32/582362 loops, longest BTC price gap 21.8s · checks with no market quote 574/18337 (book fallback used 7027) · bad close samples 75 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 146/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 146/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 333/548 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 146 tickets at every delay (right 61/146): 5s -204.43 · 10s -210.89 · 20s -196.83 · 30s -167.23. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 108, of which right 76/108. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3418 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3381 | 66.7% | 65.6% | +0.011 | -0.004 to +0.027 | $+380.88 | NO EDGE |
| Lean (bet the side BTC is on now) | 3384 | 68.0% | 67.7% | +0.002 | -0.013 to +0.018 | $+83.34 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1720 | 44.8% | 38.1% | +0.068 | +0.047 to +0.089 | $+1161.84 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 678 | 63.3% | 50.5% | +0.127 | +0.091 to +0.163 | $+863.24 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2109 -> **model is sharper**

## 3:30 left (3623 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3575 | 66.5% | 64.6% | +0.019 | +0.005 to +0.033 | $+680.73 | PASSES |
| Lean (bet the side BTC is on now) | 3581 | 72.9% | 71.8% | +0.011 | -0.003 to +0.025 | $+380.28 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2086 | 37.2% | 32.8% | +0.044 | +0.026 to +0.062 | $+924.30 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 402 | 62.2% | 51.5% | +0.107 | +0.061 to +0.153 | $+431.57 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1825 vs market 0.1860 -> **model is sharper**

## 3:00 left (3647 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3581 | 67.0% | 64.0% | +0.029 | +0.016 to +0.043 | $+1051.78 | PASSES |
| Lean (bet the side BTC is on now) | 3585 | 75.9% | 75.4% | +0.005 | -0.008 to +0.018 | $+179.46 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2316 | 31.4% | 27.9% | +0.035 | +0.019 to +0.051 | $+804.96 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 142 | 87.3% | 72.2% | +0.151 | +0.095 to +0.207 | $+214.20 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1642 vs market 0.1665 -> **model is sharper**

## 2:00 left (3643 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3359 | 61.0% | 59.0% | +0.020 | +0.008 to +0.032 | $+668.85 | PASSES |
| Lean (bet the side BTC is on now) | 3293 | 82.2% | 80.3% | +0.019 | +0.007 to +0.032 | $+632.62 | PASSES |
| Edge (model beats the ask by 3c+) | 2748 | 20.7% | 19.2% | +0.016 | +0.004 to +0.028 | $+432.37 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 92 | 90.2% | 73.0% | +0.172 | +0.110 to +0.233 | $+158.00 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1274 vs market 0.1268 -> **market is sharper**

## 1:00 left (3590 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2640 | 49.5% | 45.9% | +0.035 | +0.024 to +0.047 | $+929.98 | PASSES |
| Lean (bet the side BTC is on now) | 2157 | 86.6% | 81.4% | +0.052 | +0.038 to +0.066 | $+1125.03 | PASSES |
| Edge (model beats the ask by 3c+) | 3165 | 14.7% | 11.7% | +0.030 | +0.021 to +0.039 | $+955.70 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0805 vs market 0.0881 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3761, bias $-0.01, sd $0.27 (set BASIS_SD near 0)
- spot at open: n=3760, bias $-4.28, sd $36.57 (set BASIS_SD near 37)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4409 | 2224 | 55% | 57% |
| 60%-70% | 3938 | 2383 | 65% | 71% |
| 70%-80% | 3197 | 2142 | 75% | 82% |
| 80%-90% | 6366 | 2835 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3744 | 17741 | 0.154 | 0.1578 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3792 (3744 with decision logging, v16+)
- Markets with a signal: 1193
- Alerts attempted: 556 · delivered: 549 · delivery failed: 7
- Simulated fills (quote available, size not verified): 146
- Expired alerts: 403 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 477 markets, would have won 324, +421.90 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 222 markets, would have won 177, +603.20 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 21 markets, would have won 14, +11.04 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 508/549 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3877 · valid comparisons: 3576
- Missing/untrusted: 75 sampling gaps (>6s hole or <20 samples), 194 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.59, typical gap $8.15, worst $359.05
- Coinbase would have named the wrong winner: 92/3576 (2.6%)
- Rounds settling within $10 of the target: 365, wrong winner 86 (24%)
- Rounds settling within $25 of the target: 920, wrong winner 92 (10%)
- Rounds settling within $50 of the target: 1639, wrong winner 92 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 548 (goal: 300)
- Simulated paper trades: 146 · no-trade (expired/unconfirmed): 402
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 61/146 = 42% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -167.23 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 556
- Coinbase trade -> we received it: median 994 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1585 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 254/548 | 294 | 0 | +252.62 |
| 10s | 236/548 | 312 | 0 | +199.85 |
| 20s | 200/548 | 348 | 0 | +32.07 |
| 30s | 146/548 | 402 | 0 | -167.23 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 353 · loops: 582362 · loops over 5s: 32 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

# polybot report

Updated 2026-12-08 15:54 UTC | 17616 checkpoints logged | 16972 graded | 3589 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3541 settled rounds observed · 530 alerts (523 delivered) · **140 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 90/3383 valid rounds (2.7%) where Coinbase points at the wrong winner · missing 285
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1581 on 3541 rounds -> model sharper
3. **Simulated profit after fees:** -173.78 on 140 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.19 to +0.71
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 140 trades at the live 0.11 coefficient -185.81 · zero fee -97.65. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 241/523 · 10s 226/523 · 20s 191/523 · 30s 140/523
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 334 runs, stalls over 5s 29/551018 loops, longest BTC price gap 21.8s · checks with no market quote 532/17344 (book fallback used 6656) · bad close samples 71 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 140/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 140/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 315/522 delivered alerts (60%) vs average break-even 50% at the alert price.
- Same 140 tickets at every delay (right 58/140): 5s -208.08 · 10s -213.14 · 20s -197.84 · 30s -173.78. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 101, of which right 71/101. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3240 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3203 | 66.7% | 65.5% | +0.012 | -0.004 to +0.028 | $+380.65 | NO EDGE |
| Lean (bet the side BTC is on now) | 3206 | 68.0% | 67.7% | +0.003 | -0.013 to +0.019 | $+99.89 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1640 | 45.1% | 38.3% | +0.068 | +0.046 to +0.089 | $+1112.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 660 | 62.9% | 50.5% | +0.124 | +0.087 to +0.160 | $+817.55 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2108 -> **model is sharper**

## 3:30 left (3432 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3384 | 66.6% | 64.5% | +0.021 | +0.006 to +0.035 | $+694.83 | PASSES |
| Lean (bet the side BTC is on now) | 3390 | 72.9% | 71.8% | +0.011 | -0.003 to +0.026 | $+376.22 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1978 | 37.6% | 32.9% | +0.047 | +0.028 to +0.065 | $+920.79 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 377 | 62.9% | 51.4% | +0.115 | +0.068 to +0.162 | $+432.92 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1826 vs market 0.1866 -> **model is sharper**

## 3:00 left (3454 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3390 | 67.2% | 64.1% | +0.031 | +0.018 to +0.045 | $+1058.61 | PASSES |
| Lean (bet the side BTC is on now) | 3394 | 75.8% | 75.5% | +0.003 | -0.011 to +0.017 | $+104.66 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2199 | 31.7% | 28.1% | +0.037 | +0.020 to +0.053 | $+809.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 138 | 87.7% | 72.1% | +0.156 | +0.100 to +0.212 | $+215.38 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1643 vs market 0.1667 -> **model is sharper**

## 2:00 left (3448 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3177 | 60.8% | 59.1% | +0.017 | +0.004 to +0.029 | $+533.92 | PASSES |
| Lean (bet the side BTC is on now) | 3114 | 82.1% | 80.2% | +0.019 | +0.006 to +0.032 | $+591.55 | PASSES |
| Edge (model beats the ask by 3c+) | 2600 | 20.7% | 19.2% | +0.015 | +0.002 to +0.027 | $+387.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 86 | 89.5% | 72.8% | +0.167 | +0.102 to +0.233 | $+143.75 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1277 vs market 0.1272 -> **market is sharper**

## 1:00 left (3398 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2495 | 49.3% | 46.0% | +0.032 | +0.020 to +0.044 | $+805.31 | PASSES |
| Lean (bet the side BTC is on now) | 2038 | 86.3% | 81.3% | +0.050 | +0.036 to +0.065 | $+1022.86 | PASSES |
| Edge (model beats the ask by 3c+) | 2991 | 14.8% | 11.8% | +0.030 | +0.021 to +0.039 | $+900.02 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0815 vs market 0.0884 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3558, bias $-0.01, sd $0.28 (set BASIS_SD near 0)
- spot at open: n=3557, bias $-4.45, sd $37.29 (set BASIS_SD near 37)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4187 | 2109 | 55% | 57% |
| 60%-70% | 3708 | 2244 | 65% | 71% |
| 70%-80% | 3037 | 2028 | 75% | 82% |
| 80%-90% | 6029 | 2673 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3541 | 16792 | 0.1544 | 0.1581 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3589 (3541 with decision logging, v16+)
- Markets with a signal: 1143
- Alerts attempted: 530 · delivered: 523 · delivery failed: 7
- Simulated fills (quote available, size not verified): 140
- Expired alerts: 383 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 456 markets, would have won 310, +415.15 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 218 markets, would have won 174, +593.24 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 20 markets, would have won 14, +17.95 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 482/523 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3668 · valid comparisons: 3383
- Missing/untrusted: 71 sampling gaps (>6s hole or <20 samples), 182 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.83, typical gap $8.29, worst $359.05
- Coinbase would have named the wrong winner: 90/3383 (2.7%)
- Rounds settling within $10 of the target: 351, wrong winner 84 (24%)
- Rounds settling within $25 of the target: 880, wrong winner 90 (10%)
- Rounds settling within $50 of the target: 1555, wrong winner 90 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 522 (goal: 300)
- Simulated paper trades: 140 · no-trade (expired/unconfirmed): 382
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 58/140 = 41% vs break-even 44.9% (price paid + fee)
- Paper P&L after fees: -173.78 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 530
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1581 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 241/522 | 281 | 0 | +230.10 |
| 10s | 226/522 | 296 | 0 | +179.26 |
| 20s | 191/522 | 331 | 0 | +2.25 |
| 30s | 140/522 | 382 | 0 | -173.78 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 334 · loops: 551018 · loops over 5s: 29 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

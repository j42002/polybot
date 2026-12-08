# polybot report

Updated 2026-12-08 18:44 UTC | 17775 checkpoints logged | 17128 graded | 3622 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3574 settled rounds observed · 534 alerts (527 delivered) · **140 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 90/3414 valid rounds (2.6%) where Coinbase points at the wrong winner · missing 287
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1581 on 3574 rounds -> model sharper
3. **Simulated profit after fees:** -173.78 on 140 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.19 to +0.71
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 140 trades at the live 0.11 coefficient -185.81 · zero fee -97.65. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 245/527 · 10s 229/527 · 20s 193/527 · 30s 141/527
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 337 runs, stalls over 5s 32/555962 loops, longest BTC price gap 21.8s · checks with no market quote 534/17503 (book fallback used 6724) · bad close samples 72 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 140/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 140/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 317/525 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 140 tickets at every delay (right 58/140): 5s -208.08 · 10s -213.14 · 20s -197.84 · 30s -173.78. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 104, of which right 73/104. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3270 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3233 | 66.5% | 65.5% | +0.010 | -0.005 to +0.026 | $+333.14 | NO EDGE |
| Lean (bet the side BTC is on now) | 3236 | 67.9% | 67.7% | +0.003 | -0.013 to +0.018 | $+82.07 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1654 | 45.2% | 38.3% | +0.068 | +0.047 to +0.090 | $+1132.89 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 663 | 62.9% | 50.5% | +0.124 | +0.087 to +0.160 | $+820.74 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2043 vs market 0.2113 -> **model is sharper**

## 3:30 left (3464 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3416 | 66.5% | 64.5% | +0.020 | +0.005 to +0.034 | $+672.68 | PASSES |
| Lean (bet the side BTC is on now) | 3422 | 72.9% | 71.8% | +0.011 | -0.004 to +0.025 | $+370.09 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1997 | 37.5% | 32.9% | +0.046 | +0.028 to +0.064 | $+917.07 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 380 | 62.6% | 51.4% | +0.112 | +0.065 to +0.159 | $+426.24 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1828 vs market 0.1867 -> **model is sharper**

## 3:00 left (3486 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3422 | 67.1% | 64.0% | +0.031 | +0.017 to +0.044 | $+1049.30 | PASSES |
| Lean (bet the side BTC is on now) | 3426 | 75.8% | 75.4% | +0.004 | -0.010 to +0.017 | $+130.90 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2213 | 31.6% | 28.0% | +0.035 | +0.019 to +0.052 | $+783.74 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 138 | 87.7% | 72.1% | +0.156 | +0.100 to +0.212 | $+215.38 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1645 vs market 0.1667 -> **model is sharper**

## 2:00 left (3479 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3207 | 60.9% | 59.2% | +0.017 | +0.005 to +0.030 | $+557.30 | PASSES |
| Lean (bet the side BTC is on now) | 3144 | 82.2% | 80.2% | +0.020 | +0.007 to +0.033 | $+632.27 | PASSES |
| Edge (model beats the ask by 3c+) | 2624 | 20.7% | 19.3% | +0.014 | +0.002 to +0.027 | $+377.27 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 88 | 89.8% | 72.9% | +0.169 | +0.104 to +0.233 | $+148.31 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1276 vs market 0.1269 -> **market is sharper**

## 1:00 left (3429 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2515 | 49.4% | 46.2% | +0.033 | +0.021 to +0.044 | $+820.40 | PASSES |
| Lean (bet the side BTC is on now) | 2056 | 86.4% | 81.4% | +0.051 | +0.036 to +0.065 | $+1041.00 | PASSES |
| Edge (model beats the ask by 3c+) | 3019 | 14.7% | 11.7% | +0.030 | +0.021 to +0.039 | $+900.49 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0811 vs market 0.0880 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3591, bias $-0.01, sd $0.27 (set BASIS_SD near 0)
- spot at open: n=3590, bias $-4.44, sd $37.20 (set BASIS_SD near 37)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4230 | 2133 | 55% | 57% |
| 60%-70% | 3754 | 2270 | 65% | 71% |
| 70%-80% | 3062 | 2046 | 75% | 82% |
| 80%-90% | 6071 | 2699 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3574 | 16948 | 0.1544 | 0.1581 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3622 (3574 with decision logging, v16+)
- Markets with a signal: 1151
- Alerts attempted: 534 · delivered: 527 · delivery failed: 7
- Simulated fills (quote available, size not verified): 141
- Expired alerts: 386 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 461 markets, would have won 313, +413.22 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 218 markets, would have won 174, +593.24 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 20 markets, would have won 14, +17.95 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 486/527 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3701 · valid comparisons: 3414
- Missing/untrusted: 72 sampling gaps (>6s hole or <20 samples), 183 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.79, typical gap $8.27, worst $359.05
- Coinbase would have named the wrong winner: 90/3414 (2.6%)
- Rounds settling within $10 of the target: 353, wrong winner 84 (24%)
- Rounds settling within $25 of the target: 884, wrong winner 90 (10%)
- Rounds settling within $50 of the target: 1566, wrong winner 90 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 525 (goal: 300)
- Simulated paper trades: 140 · no-trade (expired/unconfirmed): 385
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 58/140 = 41% vs break-even 44.9% (price paid + fee)
- Paper P&L after fees: -173.78 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 534
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1581 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 244/525 | 281 | 0 | +234.21 |
| 10s | 228/525 | 297 | 0 | +176.23 |
| 20s | 192/525 | 333 | 0 | +9.69 |
| 30s | 140/525 | 385 | 0 | -173.78 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 337 · loops: 555962 · loops over 5s: 32 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

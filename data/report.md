# polybot report

Updated 2026-12-08 20:38 UTC | 17877 checkpoints logged | 17230 graded | 3643 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3595 settled rounds observed · 536 alerts (529 delivered) · **141 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 90/3434 valid rounds (2.6%) where Coinbase points at the wrong winner · missing 289
2. **Model vs market accuracy (Brier, lower is better):** model 0.1548 vs market 0.1585 on 3595 rounds -> model sharper
3. **Simulated profit after fees:** -184.34 on 141 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.25 to +0.63
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 141 trades at the live 0.11 coefficient -196.46 · zero fee -107.65. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 247/529 · 10s 231/529 · 20s 195/529 · 30s 141/529
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 339 runs, stalls over 5s 32/559262 loops, longest BTC price gap 21.8s · checks with no market quote 536/17605 (book fallback used 6776) · bad close samples 72 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 141/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 141/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 319/528 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 141 tickets at every delay (right 58/141): 5s -218.64 · 10s -223.70 · 20s -208.40 · 30s -184.34. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 106, of which right 75/106. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3289 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3252 | 66.5% | 65.5% | +0.010 | -0.006 to +0.026 | $+325.16 | NO EDGE |
| Lean (bet the side BTC is on now) | 3255 | 67.8% | 67.7% | +0.002 | -0.014 to +0.018 | $+58.80 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1659 | 45.1% | 38.3% | +0.069 | +0.047 to +0.090 | $+1140.42 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 665 | 62.9% | 50.5% | +0.124 | +0.087 to +0.160 | $+823.10 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2046 vs market 0.2117 -> **model is sharper**

## 3:30 left (3485 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3437 | 66.5% | 64.5% | +0.020 | +0.006 to +0.035 | $+696.82 | PASSES |
| Lean (bet the side BTC is on now) | 3443 | 72.8% | 71.7% | +0.010 | -0.004 to +0.025 | $+357.66 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2003 | 37.5% | 32.9% | +0.046 | +0.028 to +0.065 | $+927.21 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 381 | 62.7% | 51.5% | +0.113 | +0.066 to +0.160 | $+429.14 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1830 vs market 0.1870 -> **model is sharper**

## 3:00 left (3507 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3443 | 67.1% | 64.0% | +0.030 | +0.017 to +0.044 | $+1040.94 | PASSES |
| Lean (bet the side BTC is on now) | 3447 | 75.7% | 75.4% | +0.003 | -0.011 to +0.017 | $+100.05 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2220 | 31.6% | 28.0% | +0.036 | +0.019 to +0.052 | $+788.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 138 | 87.7% | 72.1% | +0.156 | +0.100 to +0.212 | $+215.38 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1649 vs market 0.1672 -> **model is sharper**

## 2:00 left (3500 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3226 | 60.9% | 59.1% | +0.018 | +0.006 to +0.030 | $+578.05 | PASSES |
| Lean (bet the side BTC is on now) | 3163 | 82.1% | 80.2% | +0.019 | +0.007 to +0.032 | $+605.96 | PASSES |
| Edge (model beats the ask by 3c+) | 2639 | 20.8% | 19.3% | +0.015 | +0.003 to +0.027 | $+394.19 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 88 | 89.8% | 72.9% | +0.169 | +0.104 to +0.233 | $+148.31 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1281 vs market 0.1274 -> **market is sharper**

## 1:00 left (3449 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2529 | 49.5% | 46.2% | +0.034 | +0.022 to +0.045 | $+848.45 | PASSES |
| Lean (bet the side BTC is on now) | 2069 | 86.4% | 81.3% | +0.050 | +0.036 to +0.065 | $+1040.49 | PASSES |
| Edge (model beats the ask by 3c+) | 3034 | 14.7% | 11.7% | +0.030 | +0.021 to +0.039 | $+904.38 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0814 vs market 0.0882 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3612, bias $-0.01, sd $0.27 (set BASIS_SD near 0)
- spot at open: n=3611, bias $-4.39, sd $37.13 (set BASIS_SD near 37)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4263 | 2149 | 55% | 57% |
| 60%-70% | 3781 | 2285 | 65% | 70% |
| 70%-80% | 3076 | 2057 | 75% | 82% |
| 80%-90% | 6099 | 2714 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3595 | 17050 | 0.1548 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3643 (3595 with decision logging, v16+)
- Markets with a signal: 1154
- Alerts attempted: 536 · delivered: 529 · delivery failed: 7
- Simulated fills (quote available, size not verified): 141
- Expired alerts: 388 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 461 markets, would have won 313, +413.22 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 218 markets, would have won 174, +593.24 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 20 markets, would have won 14, +17.95 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 488/529 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3723 · valid comparisons: 3434
- Missing/untrusted: 72 sampling gaps (>6s hole or <20 samples), 185 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.77, typical gap $8.25, worst $359.05
- Coinbase would have named the wrong winner: 90/3434 (2.6%)
- Rounds settling within $10 of the target: 356, wrong winner 84 (24%)
- Rounds settling within $25 of the target: 892, wrong winner 90 (10%)
- Rounds settling within $50 of the target: 1576, wrong winner 90 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 528 (goal: 300)
- Simulated paper trades: 141 · no-trade (expired/unconfirmed): 387
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 58/141 = 41% vs break-even 44.9% (price paid + fee)
- Paper P&L after fees: -184.34 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 536
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1579 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 247/528 | 281 | 0 | +245.02 |
| 10s | 231/528 | 297 | 0 | +187.04 |
| 20s | 195/528 | 333 | 0 | +20.50 |
| 30s | 141/528 | 387 | 0 | -184.34 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 339 · loops: 559262 · loops over 5s: 32 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

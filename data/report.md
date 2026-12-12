# polybot report

Updated 2026-12-12 04:19 UTC | 22153 checkpoints logged | 21011 graded | 4502 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4454 settled rounds observed · 659 alerts (649 delivered) · **166 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 98/4258 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 389
2. **Model vs market accuracy (Brier, lower is better):** model 0.1540 vs market 0.1583 on 4454 rounds -> model sharper
3. **Simulated profit after fees:** -153.09 on 166 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.71 to +0.87
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 166 trades at the live 0.11 coefficient -167.37 · zero fee -62.82. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 289/649 · 10s 268/649 · 20s 229/649 · 30s 166/649
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 423 runs, stalls over 5s 40/697840 loops, longest BTC price gap 21.8s · checks with no market quote 1029/21881 (book fallback used 8133) · bad close samples 90 · undelivered alerts 10 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 166/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 166/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 396/648 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 166 tickets at every delay (right 71/166): 5s -190.75 · 10s -196.41 · 20s -187.08 · 30s -153.09. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 123, of which right 86/123. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3964 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3924 | 65.8% | 65.5% | +0.003 | -0.011 to +0.017 | $+117.61 | NO EDGE |
| Lean (bet the side BTC is on now) | 3927 | 67.9% | 67.7% | +0.001 | -0.013 to +0.016 | $+56.07 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1993 | 45.1% | 38.0% | +0.070 | +0.051 to +0.090 | $+1399.83 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 782 | 63.4% | 50.6% | +0.129 | +0.095 to +0.162 | $+1006.18 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2047 vs market 0.2116 -> **model is sharper**

## 3:30 left (4213 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4161 | 66.3% | 64.3% | +0.020 | +0.007 to +0.033 | $+829.15 | PASSES |
| Lean (bet the side BTC is on now) | 4167 | 72.6% | 71.8% | +0.009 | -0.004 to +0.022 | $+361.69 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2415 | 38.0% | 32.8% | +0.052 | +0.035 to +0.069 | $+1248.61 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 473 | 63.0% | 51.4% | +0.116 | +0.074 to +0.158 | $+548.61 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1837 vs market 0.1883 -> **model is sharper**

## 3:00 left (4263 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4190 | 66.8% | 63.5% | +0.033 | +0.021 to +0.046 | $+1397.22 | PASSES |
| Lean (bet the side BTC is on now) | 4194 | 75.9% | 75.3% | +0.006 | -0.006 to +0.018 | $+251.69 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2696 | 32.3% | 28.1% | +0.042 | +0.027 to +0.057 | $+1126.02 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 159 | 86.2% | 72.3% | +0.139 | +0.084 to +0.193 | $+220.46 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1652 vs market 0.1682 -> **model is sharper**

## 2:00 left (4306 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3985 | 61.8% | 59.5% | +0.024 | +0.013 to +0.035 | $+948.93 | PASSES |
| Lean (bet the side BTC is on now) | 3914 | 82.6% | 80.3% | +0.024 | +0.012 to +0.035 | $+929.18 | PASSES |
| Edge (model beats the ask by 3c+) | 3229 | 21.0% | 19.2% | +0.017 | +0.006 to +0.028 | $+554.49 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 107 | 90.7% | 73.1% | +0.176 | +0.120 to +0.232 | $+188.13 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1267 vs market 0.1266 -> **market is sharper**

## 1:00 left (4265 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3145 | 49.5% | 46.1% | +0.034 | +0.024 to +0.045 | $+1074.02 | PASSES |
| Lean (bet the side BTC is on now) | 2579 | 87.1% | 81.4% | +0.057 | +0.044 to +0.070 | $+1469.25 | PASSES |
| Edge (model beats the ask by 3c+) | 3764 | 14.6% | 11.7% | +0.029 | +0.021 to +0.037 | $+1083.76 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0795 vs market 0.0874 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4468, bias $-0.01, sd $0.25 (set BASIS_SD near 0)
- spot at open: n=4467, bias $-3.66, sd $35.02 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5140 | 2619 | 55% | 58% |
| 60%-70% | 4656 | 2818 | 65% | 70% |
| 70%-80% | 3763 | 2527 | 75% | 82% |
| 80%-90% | 7441 | 3369 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4454 | 20831 | 0.154 | 0.1583 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4502 (4454 with decision logging, v16+)
- Markets with a signal: 1385
- Alerts attempted: 659 · delivered: 649 · delivery failed: 10
- Simulated fills (quote available, size not verified): 166
- Expired alerts: 483 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 547 markets, would have won 374, +508.07 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 249 markets, would have won 199, +685.94 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 26 markets, would have won 19, +31.83 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 602/649 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4647 · valid comparisons: 4258
- Missing/untrusted: 90 sampling gaps (>6s hole or <20 samples), 261 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.66, typical gap $7.88, worst $359.05
- Coinbase would have named the wrong winner: 98/4258 (2.3%)
- Rounds settling within $10 of the target: 440, wrong winner 92 (21%)
- Rounds settling within $25 of the target: 1094, wrong winner 98 (9%)
- Rounds settling within $50 of the target: 1964, wrong winner 98 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 648 (goal: 300)
- Simulated paper trades: 166 · no-trade (expired/unconfirmed): 482
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 71/166 = 43% vs break-even 44.9% (price paid + fee)
- Paper P&L after fees: -153.09 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 659
- Coinbase trade -> we received it: median 979 ms (worst 11434)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 289/648 | 359 | 0 | +311.96 |
| 10s | 268/648 | 380 | 0 | +262.87 |
| 20s | 229/648 | 419 | 0 | +79.76 |
| 30s | 166/648 | 482 | 0 | -153.09 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 423 · loops: 697840 · loops over 5s: 40 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

# polybot report

Updated 2026-12-20 10:45 UTC | 32698 checkpoints logged | 30124 graded | 6646 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6598 settled rounds observed · 872 alerts (855 delivered) · **227 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 141/6301 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 642
2. **Model vs market accuracy (Brier, lower is better):** model 0.1538 vs market 0.1573 on 6598 rounds -> model sharper
3. **Simulated profit after fees:** -213.98 on 227 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.50 to +0.61
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 227 trades at the live 0.11 coefficient -233.57 · zero fee -89.94. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 427/855 · 10s 383/855 · 20s 322/855 · 30s 227/855
5. **Max drawdown:** -263.51
6. **Loop health and missing data:** 632 runs, stalls over 5s 62/1042629 loops, longest BTC price gap 1162.7s · checks with no market quote 2462/32426 (book fallback used 11250) · bad close samples 147 · undelivered alerts 17 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 227/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 227/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 525/854 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 227 tickets at every delay (right 96/227): 5s -300.37 · 10s -306.01 · 20s -299.62 · 30s -213.98. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 200, of which right 139/200. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5561 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5516 | 65.9% | 65.6% | +0.003 | -0.009 to +0.015 | $+174.20 | NO EDGE |
| Lean (bet the side BTC is on now) | 5524 | 67.9% | 67.8% | +0.001 | -0.011 to +0.013 | $+64.09 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2723 | 44.1% | 38.0% | +0.061 | +0.044 to +0.078 | $+1665.88 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1049 | 63.2% | 50.6% | +0.126 | +0.098 to +0.155 | $+1323.41 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2091 -> **model is sharper**

## 3:30 left (5887 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5828 | 65.8% | 64.6% | +0.012 | +0.001 to +0.023 | $+709.69 | PASSES |
| Lean (bet the side BTC is on now) | 5840 | 72.7% | 72.0% | +0.007 | -0.004 to +0.018 | $+417.05 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3333 | 37.3% | 32.7% | +0.046 | +0.032 to +0.061 | $+1542.02 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 636 | 63.4% | 51.1% | +0.123 | +0.086 to +0.159 | $+781.40 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1842 vs market 0.1882 -> **model is sharper**

## 3:00 left (5998 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5911 | 66.1% | 63.7% | +0.024 | +0.014 to +0.035 | $+1429.42 | PASSES |
| Lean (bet the side BTC is on now) | 5925 | 75.8% | 75.4% | +0.004 | -0.006 to +0.014 | $+240.50 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3760 | 31.6% | 27.9% | +0.037 | +0.025 to +0.050 | $+1395.09 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 217 | 84.3% | 72.2% | +0.121 | +0.072 to +0.170 | $+263.06 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1682 -> **model is sharper**

## 2:00 left (6372 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5948 | 61.9% | 59.5% | +0.025 | +0.016 to +0.034 | $+1473.64 | PASSES |
| Lean (bet the side BTC is on now) | 5865 | 82.3% | 80.1% | +0.022 | +0.012 to +0.031 | $+1276.07 | PASSES |
| Edge (model beats the ask by 3c+) | 4769 | 21.7% | 19.6% | +0.021 | +0.011 to +0.030 | $+985.33 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 181 | 91.2% | 72.6% | +0.185 | +0.143 to +0.228 | $+335.68 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1283 vs market 0.1287 -> **model is sharper**

## 1:00 left (6306 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4712 | 49.6% | 46.5% | +0.030 | +0.022 to +0.039 | $+1436.94 | PASSES |
| Lean (bet the side BTC is on now) | 3926 | 86.7% | 81.7% | +0.050 | +0.039 to +0.060 | $+1954.29 | PASSES |
| Edge (model beats the ask by 3c+) | 5555 | 14.8% | 11.9% | +0.030 | +0.023 to +0.036 | $+1645.60 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0822 vs market 0.0885 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6612, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6610, bias $-1.61, sd $35.10 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7273 | 3738 | 55% | 57% |
| 60%-70% | 6723 | 4084 | 65% | 70% |
| 70%-80% | 5358 | 3651 | 75% | 83% |
| 80%-90% | 10759 | 4943 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6598 | 29944 | 0.1538 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6646 (6598 with decision logging, v16+)
- Markets with a signal: 1901
- Alerts attempted: 872 · delivered: 855 · delivery failed: 17
- Simulated fills (quote available, size not verified): 227
- Expired alerts: 628 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 780 markets, would have won 537, +743.82 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 341 markets, would have won 271, +901.29 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 37 markets, would have won 27, +37.01 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 804/855 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6943 · valid comparisons: 6301
- Missing/untrusted: 147 sampling gaps (>6s hole or <20 samples), 457 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.90, typical gap $16.98, worst $559.71
- Coinbase would have named the wrong winner: 141/6301 (2.2%)
- Rounds settling within $10 of the target: 735, wrong winner 130 (18%)
- Rounds settling within $25 of the target: 1793, wrong winner 137 (8%)
- Rounds settling within $50 of the target: 3155, wrong winner 137 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 854 (goal: 300)
- Simulated paper trades: 227 · no-trade (expired/unconfirmed): 627
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 96/227 = 42% vs break-even 44.7% (price paid + fee)
- Paper P&L after fees: -213.98 at $10 a trade · max drawdown: -263.51

## Ticket speed (measured, not assumed)

- Tickets: 872
- Coinbase trade -> we received it: median 997 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 385)
- Decision -> Discord accepted: median 1621 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 427/854 | 427 | 0 | +546.49 |
| 10s | 383/854 | 471 | 0 | +445.07 |
| 20s | 322/854 | 532 | 0 | +121.01 |
| 30s | 227/854 | 627 | 0 | -213.98 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 632 · loops: 1042629 · loops over 5s: 62 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

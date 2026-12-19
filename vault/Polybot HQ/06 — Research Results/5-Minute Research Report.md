---
polybot_auto: true
updated: 2026-12-19 20:44 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-19 20:29 UTC | 31914 checkpoints logged | 29591 graded | 6489 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6441 settled rounds observed · 854 alerts (838 delivered) · **222 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 136/6151 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 627
2. **Model vs market accuracy (Brier, lower is better):** model 0.1537 vs market 0.1573 on 6441 rounds -> model sharper
3. **Simulated profit after fees:** -178.67 on 222 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.39 to +0.78
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 222 trades at the live 0.11 coefficient -197.86 · zero fee -57.18. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 418/838 · 10s 376/838 · 20s 316/838 · 30s 222/838
5. **Max drawdown:** -263.51
6. **Loop health and missing data:** 617 runs, stalls over 5s 60/1017887 loops, longest BTC price gap 1162.7s · checks with no market quote 2211/31642 (book fallback used 11146) · bad close samples 142 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 222/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 222/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 514/837 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 222 tickets at every delay (right 95/222): 5s -265.13 · 10s -270.70 · 20s -264.31 · 30s -178.67. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 196, of which right 136/196. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5493 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5448 | 66.0% | 65.6% | +0.004 | -0.008 to +0.016 | $+198.97 | NO EDGE |
| Lean (bet the side BTC is on now) | 5456 | 68.0% | 67.9% | +0.002 | -0.011 to +0.014 | $+86.46 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2687 | 44.2% | 37.9% | +0.062 | +0.046 to +0.079 | $+1674.52 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1032 | 63.6% | 50.6% | +0.130 | +0.101 to +0.159 | $+1338.92 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2034 vs market 0.2090 -> **model is sharper**

## 3:30 left (5813 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5754 | 65.8% | 64.6% | +0.012 | +0.001 to +0.024 | $+713.19 | PASSES |
| Lean (bet the side BTC is on now) | 5766 | 72.8% | 72.0% | +0.007 | -0.004 to +0.019 | $+424.71 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3292 | 37.1% | 32.5% | +0.045 | +0.031 to +0.060 | $+1487.05 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 623 | 63.2% | 51.0% | +0.123 | +0.086 to +0.159 | $+763.85 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1877 -> **model is sharper**

## 3:00 left (5911 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5824 | 66.2% | 63.7% | +0.024 | +0.014 to +0.035 | $+1416.89 | PASSES |
| Lean (bet the side BTC is on now) | 5838 | 75.8% | 75.4% | +0.004 | -0.006 to +0.015 | $+245.19 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3709 | 31.7% | 27.8% | +0.038 | +0.025 to +0.051 | $+1412.14 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 214 | 84.1% | 72.3% | +0.118 | +0.069 to +0.168 | $+253.10 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1656 vs market 0.1682 -> **model is sharper**

## 2:00 left (6219 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5799 | 61.8% | 59.5% | +0.024 | +0.015 to +0.033 | $+1382.57 | PASSES |
| Lean (bet the side BTC is on now) | 5719 | 82.3% | 80.1% | +0.022 | +0.013 to +0.031 | $+1253.31 | PASSES |
| Edge (model beats the ask by 3c+) | 4661 | 21.5% | 19.5% | +0.020 | +0.011 to +0.029 | $+932.26 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 172 | 91.9% | 72.8% | +0.191 | +0.149 to +0.233 | $+328.52 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1280 vs market 0.1281 -> **model is sharper**

## 1:00 left (6155 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4587 | 49.3% | 46.3% | +0.030 | +0.021 to +0.039 | $+1363.84 | PASSES |
| Lean (bet the side BTC is on now) | 3819 | 86.7% | 81.7% | +0.050 | +0.039 to +0.060 | $+1892.20 | PASSES |
| Edge (model beats the ask by 3c+) | 5423 | 14.8% | 11.8% | +0.030 | +0.023 to +0.037 | $+1630.12 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0821 vs market 0.0888 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6455, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6453, bias $-1.77, sd $35.46 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7141 | 3664 | 55% | 57% |
| 60%-70% | 6613 | 4009 | 65% | 70% |
| 70%-80% | 5269 | 3579 | 75% | 83% |
| 80%-90% | 10557 | 4839 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6441 | 29411 | 0.1537 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6489 (6441 with decision logging, v16+)
- Markets with a signal: 1862
- Alerts attempted: 854 · delivered: 838 · delivery failed: 16
- Simulated fills (quote available, size not verified): 222
- Expired alerts: 616 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 769 markets, would have won 531, +754.04 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 332 markets, would have won 265, +894.90 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 33 markets, would have won 25, +44.55 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 787/838 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6778 · valid comparisons: 6151
- Missing/untrusted: 142 sampling gaps (>6s hole or <20 samples), 447 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.03, typical gap $17.16, worst $559.71
- Coinbase would have named the wrong winner: 136/6151 (2.2%)
- Rounds settling within $10 of the target: 704, wrong winner 125 (18%)
- Rounds settling within $25 of the target: 1721, wrong winner 132 (8%)
- Rounds settling within $50 of the target: 3042, wrong winner 132 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 837 (goal: 300)
- Simulated paper trades: 222 · no-trade (expired/unconfirmed): 615
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 95/222 = 43% vs break-even 44.6% (price paid + fee)
- Paper P&L after fees: -178.67 at $10 a trade · max drawdown: -263.51

## Ticket speed (measured, not assumed)

- Tickets: 854
- Coinbase trade -> we received it: median 995 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 385)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 418/837 | 419 | 0 | +563.54 |
| 10s | 376/837 | 461 | 0 | +477.17 |
| 20s | 316/837 | 521 | 0 | +166.94 |
| 30s | 222/837 | 615 | 0 | -178.67 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 617 · loops: 1017887 · loops over 5s: 60 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

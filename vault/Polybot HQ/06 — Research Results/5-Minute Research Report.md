---
polybot_auto: true
updated: 2026-12-05 19:07 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-05 18:39 UTC | 13807 checkpoints logged | 13300 graded | 2815 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2767 settled rounds observed · 429 alerts (422 delivered) · **119 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 82/2673 valid rounds (3.1%) where Coinbase points at the wrong winner · missing 193
2. **Model vs market accuracy (Brier, lower is better):** model 0.1557 vs market 0.1587 on 2767 rounds -> model sharper
3. **Simulated profit after fees:** -178.34 on 119 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.56 to +0.56
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 119 trades at the live 0.11 coefficient -188.51 · zero fee -114.01. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 202/422 · 10s 190/422 · 20s 163/422 · 30s 119/422
5. **Max drawdown:** -226.47
6. **Loop health and missing data:** 261 runs, stalls over 5s 21/430580 loops, longest BTC price gap 21.8s · checks with no market quote 411/13535 (book fallback used 5427) · bad close samples 55 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 119/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 119/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 252/422 delivered alerts (60%) vs average break-even 50% at the alert price.
- Same 119 tickets at every delay (right 49/119): 5s -189.96 · 10s -195.16 · 20s -184.78 · 30s -178.34. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 83, of which right 57/83. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2537 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2525 | 66.9% | 65.4% | +0.015 | -0.002 to +0.033 | $+389.63 | NO EDGE |
| Lean (bet the side BTC is on now) | 2528 | 68.0% | 67.6% | +0.004 | -0.014 to +0.021 | $+90.71 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1313 | 45.6% | 39.0% | +0.066 | +0.042 to +0.090 | $+866.63 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 549 | 62.3% | 50.7% | +0.116 | +0.076 to +0.156 | $+635.21 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2104 -> **model is sharper**

## 3:30 left (2686 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2665 | 65.7% | 64.3% | +0.014 | -0.003 to +0.030 | $+367.26 | NO EDGE |
| Lean (bet the side BTC is on now) | 2671 | 72.5% | 71.6% | +0.009 | -0.008 to +0.025 | $+232.61 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1569 | 37.5% | 33.4% | +0.041 | +0.020 to +0.062 | $+645.72 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 303 | 60.7% | 51.0% | +0.097 | +0.043 to +0.150 | $+293.49 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1850 vs market 0.1882 -> **model is sharper**

## 3:00 left (2707 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2674 | 67.4% | 63.8% | +0.035 | +0.020 to +0.051 | $+947.97 | PASSES |
| Lean (bet the side BTC is on now) | 2677 | 75.9% | 75.2% | +0.007 | -0.008 to +0.023 | $+193.72 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1736 | 32.0% | 28.8% | +0.032 | +0.014 to +0.051 | $+558.98 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 121 | 86.8% | 72.0% | +0.147 | +0.086 to +0.209 | $+178.41 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1649 vs market 0.1668 -> **model is sharper**

## 2:00 left (2704 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2508 | 61.0% | 59.6% | +0.014 | +0.000 to +0.028 | $+356.97 | PASSES |
| Lean (bet the side BTC is on now) | 2461 | 81.8% | 80.3% | +0.014 | +0.000 to +0.029 | $+355.42 | PASSES |
| Edge (model beats the ask by 3c+) | 2049 | 20.9% | 19.6% | +0.013 | -0.001 to +0.027 | $+265.81 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 77 | 88.3% | 72.4% | +0.159 | +0.086 to +0.232 | $+122.27 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1291 vs market 0.1280 -> **market is sharper**

## 1:00 left (2666 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1955 | 49.3% | 46.2% | +0.031 | +0.017 to +0.044 | $+601.79 | PASSES |
| Lean (bet the side BTC is on now) | 1609 | 86.0% | 81.5% | +0.044 | +0.028 to +0.061 | $+715.62 | PASSES |
| Edge (model beats the ask by 3c+) | 2371 | 14.6% | 11.7% | +0.028 | +0.018 to +0.039 | $+674.28 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0843 vs market 0.0896 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2810, bias $-0.01, sd $0.31 (set BASIS_SD near 0)
- spot at open: n=2809, bias $-5.04, sd $39.32 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3221 | 1638 | 55% | 57% |
| 60%-70% | 2933 | 1771 | 65% | 71% |
| 70%-80% | 2406 | 1599 | 75% | 81% |
| 80%-90% | 4729 | 2100 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2767 | 13120 | 0.1557 | 0.1587 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2815 (2767 with decision logging, v16+)
- Markets with a signal: 946
- Alerts attempted: 429 · delivered: 422 · delivery failed: 7
- Simulated fills (quote available, size not verified): 119
- Expired alerts: 303 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 376 markets, would have won 251, +267.40 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 192 markets, would have won 150, +499.20 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 384/422 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2866 · valid comparisons: 2673
- Missing/untrusted: 55 sampling gaps (>6s hole or <20 samples), 130 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.62, typical gap $8.98, worst $359.05
- Coinbase would have named the wrong winner: 82/2673 (3.1%)
- Rounds settling within $10 of the target: 299, wrong winner 76 (25%)
- Rounds settling within $25 of the target: 741, wrong winner 82 (11%)
- Rounds settling within $50 of the target: 1293, wrong winner 82 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 422 (goal: 300)
- Simulated paper trades: 119 · no-trade (expired/unconfirmed): 303
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 49/119 = 41% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -178.34 at $10 a trade · max drawdown: -226.47

## Ticket speed (measured, not assumed)

- Tickets: 429
- Coinbase trade -> we received it: median 990 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1576 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 202/422 | 220 | 0 | +128.50 |
| 10s | 190/422 | 232 | 0 | +96.76 |
| 20s | 163/422 | 259 | 0 | -4.08 |
| 30s | 119/422 | 303 | 0 | -178.34 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 261 · loops: 430580 · loops over 5s: 21 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

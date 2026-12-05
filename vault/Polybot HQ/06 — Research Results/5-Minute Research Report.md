---
polybot_auto: true
updated: 2026-12-05 18:24 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-05 17:43 UTC | 13753 checkpoints logged | 13251 graded | 2804 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2756 settled rounds observed · 428 alerts (421 delivered) · **119 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 82/2662 valid rounds (3.1%) where Coinbase points at the wrong winner · missing 193
2. **Model vs market accuracy (Brier, lower is better):** model 0.1557 vs market 0.1587 on 2756 rounds -> model sharper
3. **Simulated profit after fees:** -178.34 on 119 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.56 to +0.56
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 119 trades at the live 0.11 coefficient -188.51 · zero fee -114.01. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 202/421 · 10s 190/421 · 20s 163/421 · 30s 119/421
5. **Max drawdown:** -226.47
6. **Loop health and missing data:** 260 runs, stalls over 5s 21/428931 loops, longest BTC price gap 21.8s · checks with no market quote 408/13481 (book fallback used 5400) · bad close samples 55 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 119/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 119/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 252/421 delivered alerts (60%) vs average break-even 50% at the alert price.
- Same 119 tickets at every delay (right 49/119): 5s -189.96 · 10s -195.16 · 20s -184.78 · 30s -178.34. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 83, of which right 57/83. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2527 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2515 | 66.9% | 65.4% | +0.015 | -0.003 to +0.033 | $+382.20 | NO EDGE |
| Lean (bet the side BTC is on now) | 2518 | 68.0% | 67.7% | +0.004 | -0.014 to +0.022 | $+93.78 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1308 | 45.6% | 39.0% | +0.067 | +0.042 to +0.091 | $+870.89 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 546 | 62.5% | 50.7% | +0.117 | +0.077 to +0.157 | $+639.10 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2106 -> **model is sharper**

## 3:30 left (2676 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2655 | 65.6% | 64.3% | +0.014 | -0.003 to +0.030 | $+369.67 | NO EDGE |
| Lean (bet the side BTC is on now) | 2661 | 72.5% | 71.6% | +0.009 | -0.008 to +0.025 | $+235.02 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1564 | 37.6% | 33.4% | +0.042 | +0.021 to +0.063 | $+659.84 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 303 | 60.7% | 51.0% | +0.097 | +0.043 to +0.150 | $+293.49 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1849 vs market 0.1883 -> **model is sharper**

## 3:00 left (2698 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2665 | 67.3% | 63.8% | +0.035 | +0.020 to +0.050 | $+929.90 | PASSES |
| Lean (bet the side BTC is on now) | 2668 | 75.9% | 75.2% | +0.007 | -0.008 to +0.023 | $+192.75 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1733 | 32.0% | 28.8% | +0.032 | +0.013 to +0.050 | $+551.47 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 121 | 86.8% | 72.0% | +0.147 | +0.086 to +0.209 | $+178.41 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1649 vs market 0.1668 -> **model is sharper**

## 2:00 left (2694 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2501 | 61.1% | 59.6% | +0.015 | +0.001 to +0.029 | $+375.09 | PASSES |
| Lean (bet the side BTC is on now) | 2454 | 81.8% | 80.3% | +0.015 | +0.000 to +0.029 | $+361.33 | PASSES |
| Edge (model beats the ask by 3c+) | 2041 | 20.9% | 19.7% | +0.012 | -0.002 to +0.026 | $+248.21 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 77 | 88.3% | 72.4% | +0.159 | +0.086 to +0.232 | $+122.27 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1290 vs market 0.1278 -> **market is sharper**

## 1:00 left (2656 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1946 | 49.3% | 46.3% | +0.030 | +0.017 to +0.044 | $+591.58 | PASSES |
| Lean (bet the side BTC is on now) | 1604 | 86.0% | 81.5% | +0.045 | +0.028 to +0.061 | $+717.65 | PASSES |
| Edge (model beats the ask by 3c+) | 2361 | 14.5% | 11.7% | +0.028 | +0.018 to +0.038 | $+665.29 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0844 vs market 0.0897 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2799, bias $-0.01, sd $0.31 (set BASIS_SD near 0)
- spot at open: n=2798, bias $-4.91, sd $39.26 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3209 | 1632 | 55% | 57% |
| 60%-70% | 2921 | 1762 | 65% | 71% |
| 70%-80% | 2399 | 1595 | 75% | 81% |
| 80%-90% | 4711 | 2093 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2756 | 13071 | 0.1557 | 0.1587 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2804 (2756 with decision logging, v16+)
- Markets with a signal: 943
- Alerts attempted: 428 · delivered: 421 · delivery failed: 7
- Simulated fills (quote available, size not verified): 119
- Expired alerts: 302 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 375 markets, would have won 250, +262.94 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 191 markets, would have won 150, +503.43 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 383/421 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2855 · valid comparisons: 2662
- Missing/untrusted: 55 sampling gaps (>6s hole or <20 samples), 130 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.64, typical gap $8.99, worst $359.05
- Coinbase would have named the wrong winner: 82/2662 (3.1%)
- Rounds settling within $10 of the target: 298, wrong winner 76 (26%)
- Rounds settling within $25 of the target: 740, wrong winner 82 (11%)
- Rounds settling within $50 of the target: 1291, wrong winner 82 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 421 (goal: 300)
- Simulated paper trades: 119 · no-trade (expired/unconfirmed): 302
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 49/119 = 41% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -178.34 at $10 a trade · max drawdown: -226.47

## Ticket speed (measured, not assumed)

- Tickets: 428
- Coinbase trade -> we received it: median 990 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1576 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 202/421 | 219 | 0 | +128.50 |
| 10s | 190/421 | 231 | 0 | +96.76 |
| 20s | 163/421 | 258 | 0 | -4.08 |
| 30s | 119/421 | 302 | 0 | -178.34 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 260 · loops: 428931 · loops over 5s: 21 (0.00%)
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

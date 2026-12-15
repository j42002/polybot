---
polybot_auto: true
updated: 2026-12-15 15:53 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-15 15:48 UTC | 26697 checkpoints logged | 25387 graded | 5428 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5380 settled rounds observed · 761 alerts (746 delivered) · **194 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 120/5142 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 473
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1580 on 5380 rounds -> model sharper
3. **Simulated profit after fees:** -147.35 on 194 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.41 to +0.90
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 194 trades at the live 0.11 coefficient -164.02 · zero fee -41.90. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 362/746 · 10s 331/746 · 20s 283/746 · 30s 195/746
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 511 runs, stalls over 5s 50/843010 loops, longest BTC price gap 21.8s · checks with no market quote 1198/26425 (book fallback used 9965) · bad close samples 107 · undelivered alerts 15 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 194/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 194/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 456/744 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 194 tickets at every delay (right 85/194): 5s -203.53 · 10s -209.72 · 20s -203.31 · 30s -147.35. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 167, of which right 116/167. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4826 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4786 | 66.3% | 65.6% | +0.007 | -0.006 to +0.020 | $+336.33 | NO EDGE |
| Lean (bet the side BTC is on now) | 4789 | 67.9% | 67.8% | +0.001 | -0.012 to +0.014 | $+40.28 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2372 | 44.5% | 38.0% | +0.065 | +0.047 to +0.083 | $+1535.66 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 910 | 63.5% | 50.7% | +0.128 | +0.097 to +0.159 | $+1165.50 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2094 -> **model is sharper**

## 3:30 left (5090 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5038 | 66.3% | 64.5% | +0.018 | +0.006 to +0.030 | $+914.73 | PASSES |
| Lean (bet the side BTC is on now) | 5044 | 72.7% | 71.9% | +0.008 | -0.004 to +0.020 | $+386.53 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2888 | 37.2% | 32.6% | +0.046 | +0.030 to +0.061 | $+1320.96 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 556 | 62.8% | 51.4% | +0.114 | +0.075 to +0.153 | $+633.05 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1836 vs market 0.1874 -> **model is sharper**

## 3:00 left (5143 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5066 | 66.3% | 63.5% | +0.028 | +0.017 to +0.039 | $+1427.22 | PASSES |
| Lean (bet the side BTC is on now) | 5073 | 75.9% | 75.3% | +0.006 | -0.005 to +0.017 | $+296.72 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3241 | 32.2% | 28.0% | +0.042 | +0.028 to +0.055 | $+1353.92 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 186 | 83.9% | 72.1% | +0.117 | +0.064 to +0.171 | $+218.12 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1653 vs market 0.1684 -> **model is sharper**

## 2:00 left (5186 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4833 | 61.7% | 59.6% | +0.021 | +0.011 to +0.031 | $+1008.56 | PASSES |
| Lean (bet the side BTC is on now) | 4753 | 82.5% | 80.3% | +0.022 | +0.012 to +0.033 | $+1059.41 | PASSES |
| Edge (model beats the ask by 3c+) | 3873 | 21.0% | 19.4% | +0.016 | +0.006 to +0.027 | $+637.69 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 135 | 91.9% | 73.1% | +0.187 | +0.140 to +0.234 | $+252.99 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1277 vs market 0.1272 -> **market is sharper**

## 1:00 left (5142 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3816 | 49.5% | 46.5% | +0.030 | +0.021 to +0.040 | $+1161.68 | PASSES |
| Lean (bet the side BTC is on now) | 3158 | 86.8% | 81.8% | +0.051 | +0.039 to +0.062 | $+1600.58 | PASSES |
| Edge (model beats the ask by 3c+) | 4529 | 14.7% | 11.7% | +0.030 | +0.022 to +0.037 | $+1336.52 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0813 vs market 0.0883 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5394, bias $-0.01, sd $0.22 (set BASIS_SD near 0)
- spot at open: n=5393, bias $-2.84, sd $32.77 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6216 | 3166 | 55% | 57% |
| 60%-70% | 5716 | 3437 | 65% | 70% |
| 70%-80% | 4539 | 3059 | 75% | 83% |
| 80%-90% | 8905 | 4052 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5380 | 25207 | 0.1544 | 0.158 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5428 (5380 with decision logging, v16+)
- Markets with a signal: 1628
- Alerts attempted: 761 · delivered: 746 · delivery failed: 15
- Simulated fills (quote available, size not verified): 195
- Expired alerts: 551 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 662 markets, would have won 449, +583.89 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 285 markets, would have won 229, +784.18 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 695/746 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5615 · valid comparisons: 5142
- Missing/untrusted: 107 sampling gaps (>6s hole or <20 samples), 328 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.82, typical gap $7.51, worst $359.05
- Coinbase would have named the wrong winner: 120/5142 (2.3%)
- Rounds settling within $10 of the target: 578, wrong winner 114 (20%)
- Rounds settling within $25 of the target: 1419, wrong winner 120 (8%)
- Rounds settling within $50 of the target: 2518, wrong winner 120 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 744 (goal: 300)
- Simulated paper trades: 194 · no-trade (expired/unconfirmed): 550
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 85/194 = 44% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -147.35 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 761
- Coinbase trade -> we received it: median 990 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 361/744 | 383 | 0 | +513.76 |
| 10s | 330/744 | 414 | 0 | +459.62 |
| 20s | 282/744 | 462 | 0 | +202.01 |
| 30s | 194/744 | 550 | 0 | -147.35 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 511 · loops: 843010 · loops over 5s: 50 (0.01%)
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

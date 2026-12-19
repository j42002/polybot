---
polybot_auto: true
updated: 2026-12-19 07:15 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-19 07:10 UTC | 31244 checkpoints logged | 29132 graded | 6354 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6306 settled rounds observed · 843 alerts (827 delivered) · **217 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 127/6022 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 602
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1573 on 6306 rounds -> model sharper
3. **Simulated profit after fees:** -194.41 on 217 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.47 to +0.68
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 217 trades at the live 0.11 coefficient -213.13 · zero fee -75.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 411/827 · 10s 371/827 · 20s 311/827 · 30s 217/827
5. **Max drawdown:** -246.35
6. **Loop health and missing data:** 603 runs, stalls over 5s 60/994788 loops, longest BTC price gap 21.8s · checks with no market quote 2001/30972 (book fallback used 11084) · bad close samples 127 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 217/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 217/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 510/826 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 217 tickets at every delay (right 93/217): 5s -262.43 · 10s -270.00 · 20s -263.54 · 30s -194.41. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 194, of which right 136/194. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5440 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5400 | 66.0% | 65.7% | +0.003 | -0.009 to +0.016 | $+184.81 | NO EDGE |
| Lean (bet the side BTC is on now) | 5403 | 68.1% | 67.9% | +0.002 | -0.010 to +0.014 | $+124.69 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2660 | 44.1% | 37.9% | +0.062 | +0.045 to +0.079 | $+1657.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1016 | 63.7% | 50.6% | +0.131 | +0.102 to +0.160 | $+1328.72 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2033 vs market 0.2090 -> **model is sharper**

## 3:30 left (5745 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5692 | 65.8% | 64.6% | +0.013 | +0.001 to +0.024 | $+722.36 | PASSES |
| Lean (bet the side BTC is on now) | 5698 | 72.8% | 72.0% | +0.007 | -0.004 to +0.018 | $+408.47 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3251 | 37.0% | 32.5% | +0.045 | +0.031 to +0.060 | $+1477.73 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 612 | 63.2% | 51.0% | +0.122 | +0.085 to +0.159 | $+747.60 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1876 -> **model is sharper**

## 3:00 left (5836 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5755 | 66.2% | 63.7% | +0.025 | +0.015 to +0.036 | $+1462.29 | PASSES |
| Lean (bet the side BTC is on now) | 5763 | 75.9% | 75.4% | +0.005 | -0.005 to +0.016 | $+296.51 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3659 | 31.6% | 27.8% | +0.037 | +0.025 to +0.050 | $+1371.35 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 211 | 84.4% | 72.3% | +0.121 | +0.071 to +0.170 | $+254.78 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1654 vs market 0.1679 -> **model is sharper**

## 2:00 left (6086 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5684 | 61.9% | 59.5% | +0.023 | +0.014 to +0.033 | $+1335.69 | PASSES |
| Lean (bet the side BTC is on now) | 5592 | 82.6% | 80.3% | +0.023 | +0.014 to +0.033 | $+1289.82 | PASSES |
| Edge (model beats the ask by 3c+) | 4560 | 21.3% | 19.4% | +0.019 | +0.010 to +0.029 | $+879.29 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 166 | 92.2% | 72.8% | +0.193 | +0.151 to +0.235 | $+320.73 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1272 vs market 0.1277 -> **model is sharper**

## 1:00 left (6025 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4494 | 49.2% | 46.3% | +0.029 | +0.020 to +0.038 | $+1301.79 | PASSES |
| Lean (bet the side BTC is on now) | 3726 | 86.9% | 81.9% | +0.050 | +0.039 to +0.060 | $+1853.67 | PASSES |
| Edge (model beats the ask by 3c+) | 5309 | 14.7% | 11.8% | +0.030 | +0.023 to +0.037 | $+1583.91 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0811 vs market 0.0882 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6320, bias $-0.01, sd $0.21 (set BASIS_SD near 0)
- spot at open: n=6319, bias $-2.46, sd $31.84 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7050 | 3615 | 55% | 58% |
| 60%-70% | 6514 | 3944 | 65% | 70% |
| 70%-80% | 5198 | 3528 | 75% | 83% |
| 80%-90% | 10359 | 4749 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6306 | 28952 | 0.1535 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6354 (6306 with decision logging, v16+)
- Markets with a signal: 1830
- Alerts attempted: 843 · delivered: 827 · delivery failed: 16
- Simulated fills (quote available, size not verified): 217
- Expired alerts: 610 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 759 markets, would have won 523, +736.00 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 319 markets, would have won 256, +871.76 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 32 markets, would have won 24, +41.56 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 776/827 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6624 · valid comparisons: 6022
- Missing/untrusted: 127 sampling gaps (>6s hole or <20 samples), 437 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.66, typical gap $7.03, worst $359.05
- Coinbase would have named the wrong winner: 127/6022 (2.1%)
- Rounds settling within $10 of the target: 675, wrong winner 121 (18%)
- Rounds settling within $25 of the target: 1661, wrong winner 127 (8%)
- Rounds settling within $50 of the target: 2952, wrong winner 127 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 826 (goal: 300)
- Simulated paper trades: 217 · no-trade (expired/unconfirmed): 609
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 93/217 = 43% vs break-even 44.7% (price paid + fee)
- Paper P&L after fees: -194.41 at $10 a trade · max drawdown: -246.35

## Ticket speed (measured, not assumed)

- Tickets: 843
- Coinbase trade -> we received it: median 992 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 385)
- Decision -> Discord accepted: median 1621 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 411/826 | 415 | 0 | +587.10 |
| 10s | 371/826 | 455 | 0 | +477.87 |
| 20s | 311/826 | 515 | 0 | +167.71 |
| 30s | 217/826 | 609 | 0 | -194.41 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 603 · loops: 994788 · loops over 5s: 60 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

---
polybot_auto: true
updated: 2026-12-19 00:31 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-19 00:31 UTC | 30878 checkpoints logged | 28881 graded | 6282 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6234 settled rounds observed · 840 alerts (824 delivered) · **217 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 127/5952 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 596
2. **Model vs market accuracy (Brier, lower is better):** model 0.1538 vs market 0.1576 on 6234 rounds -> model sharper
3. **Simulated profit after fees:** -194.41 on 217 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.47 to +0.68
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 217 trades at the live 0.11 coefficient -213.13 · zero fee -75.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 410/824 · 10s 370/824 · 20s 311/824 · 30s 217/824
5. **Max drawdown:** -246.35
6. **Loop health and missing data:** 596 runs, stalls over 5s 59/983241 loops, longest BTC price gap 21.8s · checks with no market quote 1883/30606 (book fallback used 11047) · bad close samples 126 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 217/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 217/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 507/822 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 217 tickets at every delay (right 93/217): 5s -262.43 · 10s -270.00 · 20s -263.54 · 30s -194.41. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 193, of which right 135/193. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5409 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5369 | 66.0% | 65.7% | +0.003 | -0.009 to +0.015 | $+154.98 | NO EDGE |
| Lean (bet the side BTC is on now) | 5372 | 68.1% | 67.9% | +0.002 | -0.010 to +0.014 | $+97.56 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2646 | 44.2% | 37.9% | +0.063 | +0.046 to +0.080 | $+1660.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1008 | 63.7% | 50.6% | +0.131 | +0.102 to +0.160 | $+1319.12 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2035 vs market 0.2092 -> **model is sharper**

## 3:30 left (5709 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5656 | 65.8% | 64.6% | +0.013 | +0.001 to +0.024 | $+720.03 | PASSES |
| Lean (bet the side BTC is on now) | 5662 | 72.7% | 72.1% | +0.006 | -0.005 to +0.018 | $+360.89 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3234 | 36.9% | 32.4% | +0.045 | +0.030 to +0.059 | $+1452.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 608 | 63.0% | 51.0% | +0.120 | +0.083 to +0.157 | $+729.71 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1878 -> **model is sharper**

## 3:00 left (5795 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5714 | 66.2% | 63.7% | +0.025 | +0.015 to +0.036 | $+1454.15 | PASSES |
| Lean (bet the side BTC is on now) | 5722 | 75.9% | 75.4% | +0.005 | -0.006 to +0.015 | $+266.00 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3632 | 31.6% | 27.8% | +0.038 | +0.025 to +0.050 | $+1364.08 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 209 | 84.2% | 72.3% | +0.119 | +0.069 to +0.169 | $+248.98 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1656 vs market 0.1681 -> **model is sharper**

## 2:00 left (6014 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5612 | 61.9% | 59.6% | +0.024 | +0.014 to +0.033 | $+1323.76 | PASSES |
| Lean (bet the side BTC is on now) | 5522 | 82.5% | 80.2% | +0.023 | +0.013 to +0.032 | $+1258.09 | PASSES |
| Edge (model beats the ask by 3c+) | 4503 | 21.3% | 19.4% | +0.019 | +0.010 to +0.029 | $+860.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 161 | 91.9% | 72.9% | +0.190 | +0.147 to +0.233 | $+306.31 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1275 vs market 0.1278 -> **model is sharper**

## 1:00 left (5954 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4431 | 49.2% | 46.4% | +0.029 | +0.020 to +0.038 | $+1281.56 | PASSES |
| Lean (bet the side BTC is on now) | 3678 | 86.8% | 81.9% | +0.049 | +0.038 to +0.060 | $+1795.87 | PASSES |
| Edge (model beats the ask by 3c+) | 5244 | 14.8% | 11.8% | +0.030 | +0.023 to +0.037 | $+1576.95 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0812 vs market 0.0884 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6248, bias $-0.01, sd $0.21 (set BASIS_SD near 0)
- spot at open: n=6247, bias $-2.52, sd $31.93 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6999 | 3584 | 55% | 57% |
| 60%-70% | 6468 | 3914 | 65% | 70% |
| 70%-80% | 5151 | 3495 | 75% | 83% |
| 80%-90% | 10252 | 4695 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6234 | 28701 | 0.1538 | 0.1576 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6282 (6234 with decision logging, v16+)
- Markets with a signal: 1813
- Alerts attempted: 840 · delivered: 824 · delivery failed: 16
- Simulated fills (quote available, size not verified): 217
- Expired alerts: 607 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 749 markets, would have won 514, +708.67 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 315 markets, would have won 253, +862.97 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 773/824 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6548 · valid comparisons: 5952
- Missing/untrusted: 126 sampling gaps (>6s hole or <20 samples), 432 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.68, typical gap $7.06, worst $359.05
- Coinbase would have named the wrong winner: 127/5952 (2.1%)
- Rounds settling within $10 of the target: 666, wrong winner 121 (18%)
- Rounds settling within $25 of the target: 1640, wrong winner 127 (8%)
- Rounds settling within $50 of the target: 2908, wrong winner 127 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 822 (goal: 300)
- Simulated paper trades: 217 · no-trade (expired/unconfirmed): 605
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 93/217 = 43% vs break-even 44.7% (price paid + fee)
- Paper P&L after fees: -194.41 at $10 a trade · max drawdown: -246.35

## Ticket speed (measured, not assumed)

- Tickets: 840
- Coinbase trade -> we received it: median 992 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 385)
- Decision -> Discord accepted: median 1620 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 410/822 | 412 | 0 | +582.27 |
| 10s | 370/822 | 452 | 0 | +473.04 |
| 20s | 311/822 | 511 | 0 | +167.71 |
| 30s | 217/822 | 605 | 0 | -194.41 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 596 · loops: 983241 · loops over 5s: 59 (0.01%)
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

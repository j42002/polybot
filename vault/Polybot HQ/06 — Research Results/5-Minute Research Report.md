---
polybot_auto: true
updated: 2026-12-19 19:17 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-19 18:35 UTC | 31811 checkpoints logged | 29514 graded | 6468 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6420 settled rounds observed · 853 alerts (837 delivered) · **220 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 134/6131 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 625
2. **Model vs market accuracy (Brier, lower is better):** model 0.1537 vs market 0.1574 on 6420 rounds -> model sharper
3. **Simulated profit after fees:** -198.95 on 220 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.47 to +0.66
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 220 trades at the live 0.11 coefficient -217.93 · zero fee -78.85. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 417/837 · 10s 375/837 · 20s 315/837 · 30s 221/837
5. **Max drawdown:** -263.51
6. **Loop health and missing data:** 615 runs, stalls over 5s 60/1014587 loops, longest BTC price gap 1162.7s · checks with no market quote 2185/31539 (book fallback used 11136) · bad close samples 142 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 220/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 220/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 513/835 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 220 tickets at every delay (right 94/220): 5s -268.97 · 10s -274.54 · 20s -268.08 · 30s -198.95. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 196, of which right 136/196. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5484 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5439 | 66.0% | 65.7% | +0.003 | -0.009 to +0.015 | $+170.52 | NO EDGE |
| Lean (bet the side BTC is on now) | 5447 | 68.0% | 67.9% | +0.002 | -0.010 to +0.014 | $+97.30 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2682 | 44.2% | 38.0% | +0.062 | +0.045 to +0.079 | $+1667.73 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1031 | 63.5% | 50.6% | +0.129 | +0.100 to +0.158 | $+1333.14 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2034 vs market 0.2090 -> **model is sharper**

## 3:30 left (5800 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5741 | 65.8% | 64.6% | +0.012 | +0.001 to +0.023 | $+702.86 | PASSES |
| Lean (bet the side BTC is on now) | 5753 | 72.7% | 72.0% | +0.007 | -0.004 to +0.018 | $+408.57 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3284 | 37.1% | 32.5% | +0.045 | +0.031 to +0.060 | $+1491.39 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 621 | 63.3% | 51.0% | +0.123 | +0.086 to +0.160 | $+762.20 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1840 vs market 0.1878 -> **model is sharper**

## 3:00 left (5897 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5810 | 66.2% | 63.7% | +0.025 | +0.014 to +0.035 | $+1429.15 | PASSES |
| Lean (bet the side BTC is on now) | 5824 | 75.8% | 75.4% | +0.004 | -0.006 to +0.015 | $+243.73 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3699 | 31.7% | 27.9% | +0.039 | +0.026 to +0.051 | $+1427.11 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 214 | 84.1% | 72.3% | +0.118 | +0.069 to +0.168 | $+253.10 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1657 vs market 0.1684 -> **model is sharper**

## 2:00 left (6198 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5779 | 61.9% | 59.5% | +0.024 | +0.015 to +0.033 | $+1396.92 | PASSES |
| Lean (bet the side BTC is on now) | 5699 | 82.4% | 80.2% | +0.022 | +0.013 to +0.031 | $+1248.91 | PASSES |
| Edge (model beats the ask by 3c+) | 4643 | 21.5% | 19.5% | +0.020 | +0.011 to +0.030 | $+934.29 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 172 | 91.9% | 72.8% | +0.191 | +0.149 to +0.233 | $+328.52 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1279 vs market 0.1280 -> **model is sharper**

## 1:00 left (6135 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4572 | 49.2% | 46.3% | +0.030 | +0.021 to +0.038 | $+1351.74 | PASSES |
| Lean (bet the side BTC is on now) | 3805 | 86.7% | 81.7% | +0.050 | +0.039 to +0.060 | $+1886.27 | PASSES |
| Edge (model beats the ask by 3c+) | 5407 | 14.9% | 11.8% | +0.030 | +0.024 to +0.037 | $+1644.69 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0820 vs market 0.0889 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6434, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6432, bias $-1.80, sd $35.50 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7122 | 3653 | 55% | 57% |
| 60%-70% | 6588 | 3996 | 65% | 70% |
| 70%-80% | 5260 | 3571 | 75% | 83% |
| 80%-90% | 10533 | 4827 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6420 | 29334 | 0.1537 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6468 (6420 with decision logging, v16+)
- Markets with a signal: 1859
- Alerts attempted: 853 · delivered: 837 · delivery failed: 16
- Simulated fills (quote available, size not verified): 221
- Expired alerts: 616 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 769 markets, would have won 531, +754.04 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 331 markets, would have won 264, +889.23 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 33 markets, would have won 25, +44.55 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 786/837 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6756 · valid comparisons: 6131
- Missing/untrusted: 142 sampling gaps (>6s hole or <20 samples), 445 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.05, typical gap $17.19, worst $559.71
- Coinbase would have named the wrong winner: 134/6131 (2.2%)
- Rounds settling within $10 of the target: 700, wrong winner 123 (18%)
- Rounds settling within $25 of the target: 1713, wrong winner 130 (8%)
- Rounds settling within $50 of the target: 3027, wrong winner 130 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 835 (goal: 300)
- Simulated paper trades: 220 · no-trade (expired/unconfirmed): 615
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 94/220 = 43% vs break-even 44.7% (price paid + fee)
- Paper P&L after fees: -198.95 at $10 a trade · max drawdown: -263.51

## Ticket speed (measured, not assumed)

- Tickets: 853
- Coinbase trade -> we received it: median 994 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 385)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 416/835 | 419 | 0 | +559.70 |
| 10s | 374/835 | 461 | 0 | +473.33 |
| 20s | 314/835 | 521 | 0 | +163.17 |
| 30s | 220/835 | 615 | 0 | -198.95 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 615 · loops: 1014587 · loops over 5s: 60 (0.01%)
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

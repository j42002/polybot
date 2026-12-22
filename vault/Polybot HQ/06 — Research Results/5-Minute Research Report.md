---
polybot_auto: true
updated: 2026-12-22 00:54 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-22 00:23 UTC | 34738 checkpoints logged | 31930 graded | 7063 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7015 settled rounds observed · 940 alerts (921 delivered) · **240 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 146/6698 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 674
2. **Model vs market accuracy (Brier, lower is better):** model 0.1539 vs market 0.1576 on 7015 rounds -> model sharper
3. **Simulated profit after fees:** -272.30 on 240 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.64 to +0.37
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 240 trades at the live 0.11 coefficient -292.89 · zero fee -142.02. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 454/921 · 10s 400/921 · 20s 336/921 · 30s 240/921
5. **Max drawdown:** -320.43
6. **Loop health and missing data:** 671 runs, stalls over 5s 65/1106967 loops, longest BTC price gap 1162.7s · checks with no market quote 2696/34466 (book fallback used 11904) · bad close samples 153 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 240/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 240/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 564/919 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 240 tickets at every delay (right 100/240): 5s -368.47 · 10s -374.09 · 20s -360.25 · 30s -272.30. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 213, of which right 144/213. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5882 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5836 | 66.0% | 65.4% | +0.006 | -0.006 to +0.017 | $+327.40 | NO EDGE |
| Lean (bet the side BTC is on now) | 5845 | 68.0% | 67.6% | +0.003 | -0.008 to +0.015 | $+200.64 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2895 | 44.7% | 38.3% | +0.064 | +0.048 to +0.080 | $+1855.88 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1132 | 63.5% | 50.6% | +0.129 | +0.102 to +0.157 | $+1461.09 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2094 -> **model is sharper**

## 3:30 left (6225 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6165 | 65.8% | 64.4% | +0.014 | +0.003 to +0.025 | $+865.38 | PASSES |
| Lean (bet the side BTC is on now) | 6178 | 72.6% | 71.9% | +0.008 | -0.003 to +0.018 | $+474.63 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3527 | 37.6% | 32.9% | +0.046 | +0.033 to +0.060 | $+1636.86 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 680 | 62.9% | 51.0% | +0.119 | +0.084 to +0.155 | $+812.23 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1882 -> **model is sharper**

## 3:00 left (6345 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6257 | 66.0% | 63.6% | +0.024 | +0.014 to +0.034 | $+1484.09 | PASSES |
| Lean (bet the side BTC is on now) | 6272 | 75.8% | 75.2% | +0.006 | -0.004 to +0.016 | $+373.30 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3968 | 31.8% | 28.1% | +0.037 | +0.025 to +0.049 | $+1461.78 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 226 | 84.1% | 72.2% | +0.118 | +0.070 to +0.166 | $+267.61 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1683 -> **model is sharper**

## 2:00 left (6776 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6340 | 62.1% | 59.5% | +0.026 | +0.017 to +0.035 | $+1634.51 | PASSES |
| Lean (bet the side BTC is on now) | 6255 | 82.2% | 80.0% | +0.023 | +0.014 to +0.032 | $+1424.64 | PASSES |
| Edge (model beats the ask by 3c+) | 5063 | 21.9% | 19.9% | +0.020 | +0.011 to +0.029 | $+1005.57 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 198 | 90.9% | 72.5% | +0.184 | +0.144 to +0.225 | $+365.26 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1292 -> **model is sharper**

## 1:00 left (6702 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5030 | 49.7% | 46.6% | +0.031 | +0.023 to +0.040 | $+1567.24 | PASSES |
| Lean (bet the side BTC is on now) | 4199 | 86.6% | 81.6% | +0.050 | +0.040 to +0.060 | $+2106.13 | PASSES |
| Edge (model beats the ask by 3c+) | 5893 | 14.9% | 11.9% | +0.030 | +0.024 to +0.037 | $+1795.55 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0826 vs market 0.0896 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7029, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=7027, bias $-1.44, sd $34.88 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7781 | 3986 | 55% | 57% |
| 60%-70% | 7117 | 4337 | 65% | 70% |
| 70%-80% | 5673 | 3872 | 75% | 83% |
| 80%-90% | 11348 | 5231 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7015 | 31750 | 0.1539 | 0.1576 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7063 (7015 with decision logging, v16+)
- Markets with a signal: 2045
- Alerts attempted: 940 · delivered: 921 · delivery failed: 19
- Simulated fills (quote available, size not verified): 240
- Expired alerts: 681 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 832 markets, would have won 571, +777.37 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 371 markets, would have won 296, +989.15 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 5 markets, would have won 1, -14.63 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 40 markets, would have won 30, +47.64 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 869/921 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7372 · valid comparisons: 6698
- Missing/untrusted: 153 sampling gaps (>6s hole or <20 samples), 483 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.81, typical gap $16.49, worst $559.71
- Coinbase would have named the wrong winner: 146/6698 (2.2%)
- Rounds settling within $10 of the target: 792, wrong winner 135 (17%)
- Rounds settling within $25 of the target: 1948, wrong winner 142 (7%)
- Rounds settling within $50 of the target: 3407, wrong winner 142 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 919 (goal: 300)
- Simulated paper trades: 240 · no-trade (expired/unconfirmed): 679
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 100/240 = 42% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -272.30 at $10 a trade · max drawdown: -320.43

## Ticket speed (measured, not assumed)

- Tickets: 940
- Coinbase trade -> we received it: median 998 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 453/919 | 466 | 0 | +454.32 |
| 10s | 400/919 | 519 | 0 | +353.56 |
| 20s | 336/919 | 583 | 0 | +68.13 |
| 30s | 240/919 | 679 | 0 | -272.30 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 671 · loops: 1106967 · loops over 5s: 65 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

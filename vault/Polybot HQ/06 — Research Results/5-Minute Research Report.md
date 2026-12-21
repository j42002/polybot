---
polybot_auto: true
updated: 2026-12-21 23:27 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-21 23:26 UTC | 34685 checkpoints logged | 31875 graded | 7052 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7004 settled rounds observed · 937 alerts (918 delivered) · **239 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 146/6687 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 674
2. **Model vs market accuracy (Brier, lower is better):** model 0.1540 vs market 0.1576 on 7004 rounds -> model sharper
3. **Simulated profit after fees:** -261.70 on 239 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.60 to +0.41
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 239 trades at the live 0.11 coefficient -282.20 · zero fee -132.02. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 451/918 · 10s 399/918 · 20s 335/918 · 30s 239/918
5. **Max drawdown:** -309.83
6. **Loop health and missing data:** 670 runs, stalls over 5s 65/1105317 loops, longest BTC price gap 1162.7s · checks with no market quote 2696/34413 (book fallback used 11896) · bad close samples 153 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 239/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 239/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 564/917 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 239 tickets at every delay (right 100/239): 5s -357.86 · 10s -363.49 · 20s -349.65 · 30s -261.70. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 212, of which right 144/212. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5871 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5825 | 66.0% | 65.4% | +0.006 | -0.006 to +0.018 | $+341.75 | NO EDGE |
| Lean (bet the side BTC is on now) | 5834 | 68.0% | 67.6% | +0.003 | -0.008 to +0.015 | $+198.58 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2891 | 44.7% | 38.3% | +0.064 | +0.048 to +0.081 | $+1861.49 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1131 | 63.6% | 50.6% | +0.130 | +0.102 to +0.157 | $+1464.91 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2095 -> **model is sharper**

## 3:30 left (6214 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6154 | 65.9% | 64.5% | +0.014 | +0.003 to +0.025 | $+867.10 | PASSES |
| Lean (bet the side BTC is on now) | 6167 | 72.6% | 71.9% | +0.007 | -0.003 to +0.018 | $+460.83 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3519 | 37.6% | 32.9% | +0.047 | +0.033 to +0.061 | $+1651.01 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 677 | 63.1% | 51.0% | +0.121 | +0.085 to +0.156 | $+817.34 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1883 -> **model is sharper**

## 3:00 left (6334 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6246 | 66.0% | 63.6% | +0.024 | +0.014 to +0.034 | $+1478.95 | PASSES |
| Lean (bet the side BTC is on now) | 6261 | 75.8% | 75.2% | +0.006 | -0.004 to +0.016 | $+364.65 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3963 | 31.8% | 28.1% | +0.037 | +0.025 to +0.049 | $+1468.26 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 226 | 84.1% | 72.2% | +0.118 | +0.070 to +0.166 | $+267.61 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1683 -> **model is sharper**

## 2:00 left (6765 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6329 | 62.1% | 59.5% | +0.026 | +0.017 to +0.035 | $+1631.39 | PASSES |
| Lean (bet the side BTC is on now) | 6244 | 82.2% | 80.0% | +0.023 | +0.014 to +0.032 | $+1409.88 | PASSES |
| Edge (model beats the ask by 3c+) | 5054 | 21.9% | 19.9% | +0.020 | +0.011 to +0.029 | $+1011.90 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 198 | 90.9% | 72.5% | +0.184 | +0.144 to +0.225 | $+365.26 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1292 -> **model is sharper**

## 1:00 left (6691 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5019 | 49.7% | 46.6% | +0.031 | +0.023 to +0.040 | $+1559.90 | PASSES |
| Lean (bet the side BTC is on now) | 4188 | 86.6% | 81.6% | +0.050 | +0.040 to +0.060 | $+2094.35 | PASSES |
| Edge (model beats the ask by 3c+) | 5883 | 14.9% | 11.9% | +0.030 | +0.024 to +0.037 | $+1793.01 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0827 vs market 0.0897 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7018, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=7016, bias $-1.45, sd $34.91 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7767 | 3978 | 55% | 57% |
| 60%-70% | 7102 | 4328 | 65% | 70% |
| 70%-80% | 5664 | 3867 | 75% | 83% |
| 80%-90% | 11331 | 5223 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7004 | 31695 | 0.154 | 0.1576 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7052 (7004 with decision logging, v16+)
- Markets with a signal: 2041
- Alerts attempted: 937 · delivered: 918 · delivery failed: 19
- Simulated fills (quote available, size not verified): 239
- Expired alerts: 679 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 831 markets, would have won 571, +782.41 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 370 markets, would have won 295, +983.78 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 5 markets, would have won 1, -14.63 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 40 markets, would have won 30, +47.64 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 866/918 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7361 · valid comparisons: 6687
- Missing/untrusted: 153 sampling gaps (>6s hole or <20 samples), 483 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.81, typical gap $16.50, worst $559.71
- Coinbase would have named the wrong winner: 146/6687 (2.2%)
- Rounds settling within $10 of the target: 791, wrong winner 135 (17%)
- Rounds settling within $25 of the target: 1942, wrong winner 142 (7%)
- Rounds settling within $50 of the target: 3398, wrong winner 142 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 917 (goal: 300)
- Simulated paper trades: 239 · no-trade (expired/unconfirmed): 678
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 100/239 = 42% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -261.70 at $10 a trade · max drawdown: -309.83

## Ticket speed (measured, not assumed)

- Tickets: 937
- Coinbase trade -> we received it: median 997 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 614)
- Decision -> Discord accepted: median 1626 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 451/917 | 466 | 0 | +475.39 |
| 10s | 399/917 | 518 | 0 | +364.16 |
| 20s | 335/917 | 582 | 0 | +78.73 |
| 30s | 239/917 | 678 | 0 | -261.70 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 670 · loops: 1105317 · loops over 5s: 65 (0.01%)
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

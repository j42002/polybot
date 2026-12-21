---
polybot_auto: true
updated: 2026-12-21 06:19 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-21 06:18 UTC | 33743 checkpoints logged | 31066 graded | 6859 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6811 settled rounds observed · 912 alerts (893 delivered) · **233 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 144/6504 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 659
2. **Model vs market accuracy (Brier, lower is better):** model 0.1538 vs market 0.1573 on 6811 rounds -> model sharper
3. **Simulated profit after fees:** -216.18 on 233 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.46 to +0.61
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 233 trades at the live 0.11 coefficient -236.18 · zero fee -89.56. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 439/893 · 10s 391/893 · 20s 328/893 · 30s 233/893
5. **Max drawdown:** -273.75
6. **Loop health and missing data:** 652 runs, stalls over 5s 65/1075617 loops, longest BTC price gap 1162.7s · checks with no market quote 2565/33471 (book fallback used 11580) · bad close samples 150 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 233/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 233/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 551/892 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 233 tickets at every delay (right 99/233): 5s -310.06 · 10s -315.70 · 20s -301.82 · 30s -216.18. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 206, of which right 141/206. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5731 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5685 | 65.9% | 65.5% | +0.004 | -0.008 to +0.016 | $+246.87 | NO EDGE |
| Lean (bet the side BTC is on now) | 5694 | 68.0% | 67.7% | +0.003 | -0.009 to +0.015 | $+169.06 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2825 | 44.5% | 38.2% | +0.063 | +0.047 to +0.080 | $+1791.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1101 | 63.6% | 50.6% | +0.129 | +0.101 to +0.157 | $+1424.74 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2094 -> **model is sharper**

## 3:30 left (6067 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6007 | 65.9% | 64.5% | +0.014 | +0.004 to +0.025 | $+870.52 | PASSES |
| Lean (bet the side BTC is on now) | 6020 | 72.7% | 71.9% | +0.008 | -0.003 to +0.019 | $+474.31 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3438 | 37.5% | 32.8% | +0.047 | +0.033 to +0.061 | $+1617.87 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 660 | 63.8% | 51.2% | +0.126 | +0.091 to +0.162 | $+833.89 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1882 -> **model is sharper**

## 3:00 left (6180 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6093 | 66.1% | 63.6% | +0.024 | +0.014 to +0.035 | $+1484.37 | PASSES |
| Lean (bet the side BTC is on now) | 6107 | 75.8% | 75.2% | +0.006 | -0.004 to +0.016 | $+354.77 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3870 | 31.7% | 28.0% | +0.037 | +0.024 to +0.049 | $+1424.86 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 220 | 84.5% | 72.3% | +0.123 | +0.075 to +0.171 | $+270.13 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1682 -> **model is sharper**

## 2:00 left (6580 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6152 | 62.1% | 59.5% | +0.026 | +0.017 to +0.035 | $+1589.53 | PASSES |
| Lean (bet the side BTC is on now) | 6067 | 82.3% | 80.0% | +0.023 | +0.014 to +0.032 | $+1393.90 | PASSES |
| Edge (model beats the ask by 3c+) | 4920 | 21.7% | 19.8% | +0.020 | +0.011 to +0.029 | $+980.52 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 190 | 91.1% | 72.6% | +0.184 | +0.143 to +0.226 | $+350.43 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1281 vs market 0.1284 -> **model is sharper**

## 1:00 left (6508 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4876 | 49.6% | 46.6% | +0.030 | +0.021 to +0.038 | $+1452.91 | PASSES |
| Lean (bet the side BTC is on now) | 4069 | 86.6% | 81.6% | +0.050 | +0.040 to +0.060 | $+2032.21 | PASSES |
| Edge (model beats the ask by 3c+) | 5726 | 14.8% | 11.9% | +0.029 | +0.023 to +0.036 | $+1674.20 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0825 vs market 0.0887 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6825, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6823, bias $-1.43, sd $35.29 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7563 | 3873 | 55% | 57% |
| 60%-70% | 6910 | 4208 | 65% | 70% |
| 70%-80% | 5525 | 3765 | 75% | 83% |
| 80%-90% | 11057 | 5084 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6811 | 30886 | 0.1538 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6859 (6811 with decision logging, v16+)
- Markets with a signal: 1982
- Alerts attempted: 912 · delivered: 893 · delivery failed: 19
- Simulated fills (quote available, size not verified): 233
- Expired alerts: 660 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 805 markets, would have won 554, +767.61 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 363 markets, would have won 291, +981.06 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 38 markets, would have won 28, +40.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 842/893 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7163 · valid comparisons: 6504
- Missing/untrusted: 150 sampling gaps (>6s hole or <20 samples), 471 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.82, typical gap $16.73, worst $559.71
- Coinbase would have named the wrong winner: 144/6504 (2.2%)
- Rounds settling within $10 of the target: 765, wrong winner 133 (17%)
- Rounds settling within $25 of the target: 1874, wrong winner 140 (7%)
- Rounds settling within $50 of the target: 3284, wrong winner 140 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 892 (goal: 300)
- Simulated paper trades: 233 · no-trade (expired/unconfirmed): 659
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 99/233 = 42% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -216.18 at $10 a trade · max drawdown: -273.75

## Ticket speed (measured, not assumed)

- Tickets: 912
- Coinbase trade -> we received it: median 997 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 385)
- Decision -> Discord accepted: median 1619 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 439/892 | 453 | 0 | +519.35 |
| 10s | 391/892 | 501 | 0 | +414.67 |
| 20s | 328/892 | 564 | 0 | +118.81 |
| 30s | 233/892 | 659 | 0 | -216.18 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 652 · loops: 1075617 · loops over 5s: 65 (0.01%)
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

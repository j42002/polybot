---
polybot_auto: true
updated: 2026-11-28 21:22 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-11-28 21:21 UTC | 4657 checkpoints logged | 4454 graded | 941 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 893 settled rounds observed · 156 alerts (151 delivered) · **38 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 30/873 valid rounds (3.4%) where Coinbase points at the wrong winner · missing 50
2. **Model vs market accuracy (Brier, lower is better):** model 0.1589 vs market 0.1624 on 893 rounds -> model sharper
3. **Simulated profit after fees:** +35.10 on 38 trades of $10 · win rate 53% vs break-even 49%, 95% range per trade -2.77 to +4.62
4. **Quote available at simulated tap (size not verified):** 5s 53/151 · 10s 51/151 · 20s 44/151 · 30s 38/151
5. **Max drawdown:** -60.71
6. **Loop health and missing data:** 84 runs, stalls over 5s 15/138555 loops, longest BTC price gap 21.8s · checks with no market quote 104/4385 (book fallback used 1796) · bad close samples 20 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 38/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 38/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 94/151 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 38 tickets at every delay (right 20/38): 5s +30.17 · 10s +28.26 · 20s +33.35 · 30s +35.10. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 15, of which right 11/15. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (874 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 872 | 66.7% | 64.6% | +0.022 | -0.009 to +0.052 | $+189.50 | NO EDGE |
| Lean (bet the side BTC is on now) | 874 | 66.8% | 66.9% | -0.000 | -0.031 to +0.030 | $-4.22 | NO EDGE |
| Edge (model beats the ask by 3c+) | 453 | 50.8% | 43.0% | +0.078 | +0.036 to +0.119 | $+352.12 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 217 | 65.4% | 52.1% | +0.133 | +0.069 to +0.197 | $+288.36 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2077 vs market 0.2148 -> **model is sharper**

## 3:30 left (889 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 885 | 66.7% | 63.4% | +0.032 | +0.004 to +0.061 | $+287.34 | PASSES |
| Lean (bet the side BTC is on now) | 889 | 70.5% | 71.0% | -0.004 | -0.033 to +0.024 | $-39.21 | NO EDGE |
| Edge (model beats the ask by 3c+) | 510 | 38.4% | 35.4% | +0.030 | -0.007 to +0.068 | $+153.69 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 108 | 57.4% | 51.6% | +0.058 | -0.033 to +0.149 | $+62.41 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1924 vs market 0.1936 -> **model is sharper**

## 3:00 left (896 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 894 | 65.5% | 62.1% | +0.034 | +0.007 to +0.061 | $+306.18 | PASSES |
| Lean (bet the side BTC is on now) | 895 | 75.5% | 74.1% | +0.014 | -0.013 to +0.041 | $+127.71 | NO EDGE |
| Edge (model beats the ask by 3c+) | 546 | 35.5% | 31.1% | +0.044 | +0.010 to +0.078 | $+240.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 48 | 89.6% | 71.8% | +0.178 | +0.088 to +0.267 | $+85.25 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1681 vs market 0.1730 -> **model is sharper**

## 2:00 left (903 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 859 | 61.2% | 58.7% | +0.025 | +0.001 to +0.049 | $+214.00 | PASSES |
| Lean (bet the side BTC is on now) | 844 | 82.3% | 79.9% | +0.025 | +0.000 to +0.049 | $+207.27 | PASSES |
| Edge (model beats the ask by 3c+) | 667 | 23.2% | 21.3% | +0.019 | -0.006 to +0.044 | $+126.58 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 28 | 92.9% | 73.8% | +0.190 | +0.094 to +0.287 | $+53.23 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1272 vs market 0.1263 -> **market is sharper**

## 1:00 left (892 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 671 | 49.3% | 48.2% | +0.011 | -0.013 to +0.036 | $+77.01 | NO EDGE |
| Lean (bet the side BTC is on now) | 571 | 85.3% | 81.8% | +0.035 | +0.007 to +0.063 | $+199.33 | PASSES |
| Edge (model beats the ask by 3c+) | 788 | 15.6% | 12.2% | +0.034 | +0.015 to +0.053 | $+269.26 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0890 vs market 0.0960 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=941, bias $-0.04, sd $0.53 (set BASIS_SD near 1)
- spot at open: n=941, bias $-4.18, sd $21.53 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1104 | 564 | 55% | 56% |
| 60%-70% | 1003 | 603 | 65% | 69% |
| 70%-80% | 830 | 546 | 75% | 81% |
| 80%-90% | 1506 | 666 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 893 | 4274 | 0.1589 | 0.1624 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 941 (893 with decision logging, v16+)
- Markets with a signal: 355
- Alerts attempted: 156 · delivered: 151 · delivery failed: 5
- Simulated fills (quote available, size not verified): 38
- Expired alerts: 113 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 142 markets, would have won 96, +101.17 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 73 markets, would have won 55, +165.57 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 10 markets, would have won 7, +9.56 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 137/151 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 923 · valid comparisons: 873
- Missing/untrusted: 20 sampling gaps (>6s hole or <20 samples), 30 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-3.17, typical gap $4.16, worst $20.80
- Coinbase would have named the wrong winner: 30/873 (3.4%)
- Rounds settling within $10 of the target: 141, wrong winner 29 (21%)
- Rounds settling within $25 of the target: 335, wrong winner 30 (9%)
- Rounds settling within $50 of the target: 530, wrong winner 30 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 151 (goal: 300)
- Simulated paper trades: 38 · no-trade (expired/unconfirmed): 113
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 20/38 = 53% vs break-even 48.6% (price paid + fee)
- Paper P&L after fees: +35.10 at $10 a trade · max drawdown: -60.71

## Ticket speed (measured, not assumed)

- Tickets: 156
- Coinbase trade -> we received it: median 994 ms (worst 6396)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 240)
- Decision -> Discord accepted: median 1547 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 53/151 | 98 | 0 | +111.28 |
| 10s | 51/151 | 100 | 0 | +82.17 |
| 20s | 44/151 | 107 | 0 | +74.58 |
| 30s | 38/151 | 113 | 0 | +35.10 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 84 · loops: 138555 · loops over 5s: 15 (0.01%)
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

---
polybot_auto: true
updated: 2026-11-29 07:47 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-11-29 07:30 UTC | 5237 checkpoints logged | 5030 graded | 1060 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1012 settled rounds observed · 181 alerts (176 delivered) · **53 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 40/987 valid rounds (4.1%) where Coinbase points at the wrong winner · missing 57
2. **Model vs market accuracy (Brier, lower is better):** model 0.1592 vs market 0.1621 on 1012 rounds -> model sharper
3. **Simulated profit after fees:** -15.93 on 53 trades of $10 · win rate 47% vs break-even 48%, 95% range per trade -3.42 to +2.81
4. **Quote available at simulated tap (size not verified):** 5s 71/176 · 10s 69/176 · 20s 62/176 · 30s 54/176
5. **Max drawdown:** -64.06
6. **Loop health and missing data:** 95 runs, stalls over 5s 18/156699 loops, longest BTC price gap 21.8s · checks with no market quote 110/4965 (book fallback used 2014) · bad close samples 24 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 53/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 53/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 106/175 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 53 tickets at every delay (right 25/53): 5s -24.05 · 10s -26.21 · 20s -13.74 · 30s -15.93. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 17, of which right 12/17. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (988 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 985 | 67.1% | 64.9% | +0.022 | -0.007 to +0.051 | $+218.92 | NO EDGE |
| Lean (bet the side BTC is on now) | 988 | 67.2% | 67.0% | +0.002 | -0.027 to +0.031 | $+20.82 | NO EDGE |
| Edge (model beats the ask by 3c+) | 521 | 50.5% | 42.7% | +0.078 | +0.039 to +0.117 | $+405.69 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 250 | 64.8% | 52.1% | +0.127 | +0.068 to +0.187 | $+318.61 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2071 vs market 0.2145 -> **model is sharper**

## 3:30 left (1007 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1002 | 66.3% | 63.5% | +0.028 | +0.001 to +0.055 | $+281.03 | PASSES |
| Lean (bet the side BTC is on now) | 1007 | 70.7% | 71.1% | -0.003 | -0.031 to +0.024 | $-34.86 | NO EDGE |
| Edge (model beats the ask by 3c+) | 581 | 38.0% | 35.6% | +0.024 | -0.011 to +0.060 | $+140.03 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 124 | 54.8% | 51.7% | +0.032 | -0.054 to +0.118 | $+39.33 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1920 vs market 0.1926 -> **model is sharper**

## 3:00 left (1013 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1010 | 65.2% | 62.4% | +0.028 | +0.003 to +0.053 | $+283.68 | PASSES |
| Lean (bet the side BTC is on now) | 1011 | 75.4% | 74.2% | +0.012 | -0.014 to +0.037 | $+118.11 | NO EDGE |
| Edge (model beats the ask by 3c+) | 633 | 34.6% | 31.4% | +0.032 | +0.001 to +0.063 | $+202.65 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 56 | 85.7% | 72.0% | +0.137 | +0.043 to +0.231 | $+76.83 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1696 vs market 0.1720 -> **model is sharper**

## 2:00 left (1018 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 966 | 61.4% | 58.9% | +0.025 | +0.002 to +0.047 | $+239.51 | PASSES |
| Lean (bet the side BTC is on now) | 950 | 82.3% | 80.1% | +0.022 | -0.001 to +0.045 | $+211.81 | NO EDGE |
| Edge (model beats the ask by 3c+) | 755 | 22.8% | 20.8% | +0.020 | -0.004 to +0.043 | $+149.60 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 30 | 90.0% | 73.9% | +0.161 | +0.052 to +0.270 | $+48.35 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1277 vs market 0.1266 -> **market is sharper**

## 1:00 left (1004 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 757 | 48.6% | 47.3% | +0.013 | -0.010 to +0.036 | $+98.80 | NO EDGE |
| Lean (bet the side BTC is on now) | 639 | 85.3% | 81.4% | +0.039 | +0.012 to +0.066 | $+247.99 | PASSES |
| Edge (model beats the ask by 3c+) | 887 | 15.0% | 11.8% | +0.032 | +0.014 to +0.049 | $+279.78 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0886 vs market 0.0952 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1060, bias $-0.04, sd $0.50 (set BASIS_SD near 1)
- spot at open: n=1059, bias $-4.62, sd $20.62 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1232 | 624 | 55% | 57% |
| 60%-70% | 1116 | 666 | 65% | 70% |
| 70%-80% | 946 | 616 | 75% | 79% |
| 80%-90% | 1725 | 754 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1012 | 4850 | 0.1592 | 0.1621 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1060 (1012 with decision logging, v16+)
- Markets with a signal: 407
- Alerts attempted: 181 · delivered: 176 · delivery failed: 5
- Simulated fills (quote available, size not verified): 54
- Expired alerts: 122 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 161 markets, would have won 105, +71.16 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 87 markets, would have won 65, +191.22 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 11 markets, would have won 8, +14.02 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 161/176 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1044 · valid comparisons: 987
- Missing/untrusted: 24 sampling gaps (>6s hole or <20 samples), 33 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-3.61, typical gap $4.36, worst $20.80
- Coinbase would have named the wrong winner: 40/987 (4.1%)
- Rounds settling within $10 of the target: 163, wrong winner 39 (24%)
- Rounds settling within $25 of the target: 391, wrong winner 40 (10%)
- Rounds settling within $50 of the target: 628, wrong winner 40 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 175 (goal: 300)
- Simulated paper trades: 53 · no-trade (expired/unconfirmed): 122
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 25/53 = 47% vs break-even 48.2% (price paid + fee)
- Paper P&L after fees: -15.93 at $10 a trade · max drawdown: -64.06

## Ticket speed (measured, not assumed)

- Tickets: 181
- Coinbase trade -> we received it: median 1027 ms (worst 9137)
- Coinbase request round trip: median 14 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 69 ms (worst 240)
- Decision -> Discord accepted: median 1537 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 70/175 | 105 | 0 | +60.40 |
| 10s | 68/175 | 107 | 0 | +31.04 |
| 20s | 61/175 | 114 | 0 | +30.83 |
| 30s | 53/175 | 122 | 0 | -15.93 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 95 · loops: 156699 · loops over 5s: 18 (0.01%)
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

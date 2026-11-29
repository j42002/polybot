---
polybot_auto: true
updated: 2026-11-29 11:13 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-11-29 11:12 UTC | 5444 checkpoints logged | 5234 graded | 1102 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1054 settled rounds observed · 194 alerts (189 delivered) · **59 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 41/1029 valid rounds (4.0%) where Coinbase points at the wrong winner · missing 59
2. **Model vs market accuracy (Brier, lower is better):** model 0.1582 vs market 0.1612 on 1054 rounds -> model sharper
3. **Simulated profit after fees:** -0.03 on 59 trades of $10 · win rate 47% vs break-even 48%, 95% range per trade -3.04 to +3.04
4. **Quote available at simulated tap (size not verified):** 5s 83/189 · 10s 81/189 · 20s 74/189 · 30s 60/189
5. **Max drawdown:** -74.45
6. **Loop health and missing data:** 99 runs, stalls over 5s 18/163298 loops, longest BTC price gap 21.8s · checks with no market quote 110/5172 (book fallback used 2106) · bad close samples 24 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 59/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 59/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 115/188 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 59 tickets at every delay (right 28/59): 5s -28.01 · 10s -30.17 · 20s -17.70 · 30s -0.03. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 23, of which right 17/23. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1030 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1027 | 67.7% | 64.9% | +0.028 | +0.000 to +0.056 | $+288.42 | PASSES |
| Lean (bet the side BTC is on now) | 1030 | 67.9% | 67.0% | +0.009 | -0.019 to +0.037 | $+93.52 | NO EDGE |
| Edge (model beats the ask by 3c+) | 548 | 51.5% | 43.3% | +0.082 | +0.044 to +0.120 | $+448.69 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 268 | 64.9% | 52.0% | +0.129 | +0.072 to +0.187 | $+345.82 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2047 vs market 0.2129 -> **model is sharper**

## 3:30 left (1048 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1043 | 66.3% | 63.6% | +0.027 | +0.000 to +0.053 | $+278.15 | PASSES |
| Lean (bet the side BTC is on now) | 1048 | 71.1% | 71.2% | -0.001 | -0.027 to +0.026 | $-7.41 | NO EDGE |
| Edge (model beats the ask by 3c+) | 605 | 38.7% | 36.1% | +0.026 | -0.009 to +0.061 | $+156.52 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 127 | 55.1% | 51.7% | +0.034 | -0.050 to +0.119 | $+43.67 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1902 vs market 0.1907 -> **model is sharper**

## 3:00 left (1054 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1050 | 65.1% | 62.6% | +0.025 | +0.000 to +0.050 | $+262.90 | PASSES |
| Lean (bet the side BTC is on now) | 1051 | 75.5% | 74.2% | +0.013 | -0.012 to +0.038 | $+137.26 | NO EDGE |
| Edge (model beats the ask by 3c+) | 663 | 34.5% | 31.6% | +0.030 | -0.001 to +0.060 | $+197.16 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 62 | 83.9% | 71.9% | +0.120 | +0.027 to +0.212 | $+74.25 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1687 vs market 0.1711 -> **model is sharper**

## 2:00 left (1058 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1004 | 61.0% | 58.6% | +0.024 | +0.002 to +0.046 | $+237.98 | PASSES |
| Lean (bet the side BTC is on now) | 985 | 82.2% | 80.0% | +0.023 | +0.000 to +0.045 | $+222.30 | PASSES |
| Edge (model beats the ask by 3c+) | 786 | 22.8% | 20.9% | +0.019 | -0.005 to +0.042 | $+146.22 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 31 | 90.3% | 74.0% | +0.163 | +0.058 to +0.269 | $+50.58 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1278 vs market 0.1269 -> **market is sharper**

## 1:00 left (1044 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 791 | 48.3% | 47.2% | +0.011 | -0.012 to +0.033 | $+83.21 | NO EDGE |
| Lean (bet the side BTC is on now) | 665 | 85.1% | 81.3% | +0.039 | +0.012 to +0.065 | $+256.54 | PASSES |
| Edge (model beats the ask by 3c+) | 920 | 15.0% | 11.8% | +0.032 | +0.014 to +0.049 | $+292.55 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0886 vs market 0.0955 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1102, bias $-0.03, sd $0.49 (set BASIS_SD near 0)
- spot at open: n=1101, bias $-4.99, sd $20.64 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1270 | 642 | 55% | 57% |
| 60%-70% | 1156 | 690 | 65% | 70% |
| 70%-80% | 985 | 640 | 75% | 80% |
| 80%-90% | 1812 | 783 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1054 | 5054 | 0.1582 | 0.1612 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1102 (1054 with decision logging, v16+)
- Markets with a signal: 430
- Alerts attempted: 194 · delivered: 189 · delivery failed: 5
- Simulated fills (quote available, size not verified): 60
- Expired alerts: 129 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 168 markets, would have won 109, +67.48 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 93 markets, would have won 69, +201.07 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 11 markets, would have won 8, +14.02 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 171/189 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1088 · valid comparisons: 1029
- Missing/untrusted: 24 sampling gaps (>6s hole or <20 samples), 35 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-3.91, typical gap $4.59, worst $21.03
- Coinbase would have named the wrong winner: 41/1029 (4.0%)
- Rounds settling within $10 of the target: 167, wrong winner 40 (24%)
- Rounds settling within $25 of the target: 405, wrong winner 41 (10%)
- Rounds settling within $50 of the target: 656, wrong winner 41 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 188 (goal: 300)
- Simulated paper trades: 59 · no-trade (expired/unconfirmed): 129
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 28/59 = 47% vs break-even 47.8% (price paid + fee)
- Paper P&L after fees: -0.03 at $10 a trade · max drawdown: -74.45

## Ticket speed (measured, not assumed)

- Tickets: 194
- Coinbase trade -> we received it: median 1011 ms (worst 9137)
- Coinbase request round trip: median 14 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 240)
- Decision -> Discord accepted: median 1547 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 82/188 | 106 | 0 | +85.39 |
| 10s | 80/188 | 108 | 0 | +56.03 |
| 20s | 73/188 | 115 | 0 | +55.82 |
| 30s | 59/188 | 129 | 0 | -0.03 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 99 · loops: 163298 · loops over 5s: 18 (0.01%)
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

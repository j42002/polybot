---
polybot_auto: true
updated: 2026-11-29 00:10 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-11-29 00:08 UTC | 4817 checkpoints logged | 4617 graded | 975 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 927 settled rounds observed · 161 alerts (156 delivered) · **39 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 34/907 valid rounds (3.7%) where Coinbase points at the wrong winner · missing 49
2. **Model vs market accuracy (Brier, lower is better):** model 0.1596 vs market 0.1632 on 927 rounds -> model sharper
3. **Simulated profit after fees:** +24.71 on 39 trades of $10 · win rate 51% vs break-even 49%, 95% range per trade -3.01 to +4.28
4. **Quote available at simulated tap (size not verified):** 5s 54/156 · 10s 52/156 · 20s 45/156 · 30s 39/156
5. **Max drawdown:** -60.71
6. **Loop health and missing data:** 87 runs, stalls over 5s 15/143505 loops, longest BTC price gap 21.8s · checks with no market quote 104/4545 (book fallback used 1868) · bad close samples 20 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 39/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 39/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 98/156 delivered alerts (63%) vs average break-even 51% at the alert price.
- Same 39 tickets at every delay (right 20/39): 5s +19.78 · 10s +17.87 · 20s +22.96 · 30s +24.71. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 15, of which right 11/15. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (908 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 906 | 66.8% | 64.6% | +0.021 | -0.009 to +0.051 | $+193.68 | NO EDGE |
| Lean (bet the side BTC is on now) | 908 | 67.1% | 66.9% | +0.002 | -0.029 to +0.032 | $+14.17 | NO EDGE |
| Edge (model beats the ask by 3c+) | 469 | 50.7% | 42.8% | +0.079 | +0.038 to +0.120 | $+370.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 225 | 65.8% | 52.1% | +0.137 | +0.074 to +0.199 | $+307.58 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2074 vs market 0.2149 -> **model is sharper**

## 3:30 left (923 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 919 | 66.3% | 63.4% | +0.029 | +0.001 to +0.057 | $+266.47 | PASSES |
| Lean (bet the side BTC is on now) | 923 | 70.4% | 71.0% | -0.006 | -0.034 to +0.023 | $-53.64 | NO EDGE |
| Edge (model beats the ask by 3c+) | 528 | 37.7% | 35.3% | +0.024 | -0.013 to +0.061 | $+126.67 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 111 | 55.9% | 51.8% | +0.041 | -0.050 to +0.131 | $+45.24 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1930 vs market 0.1933 -> **model is sharper**

## 3:00 left (929 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 926 | 65.0% | 62.3% | +0.027 | +0.000 to +0.053 | $+247.33 | PASSES |
| Lean (bet the side BTC is on now) | 927 | 75.5% | 74.2% | +0.013 | -0.014 to +0.040 | $+120.78 | NO EDGE |
| Edge (model beats the ask by 3c+) | 570 | 35.1% | 31.0% | +0.041 | +0.008 to +0.074 | $+232.19 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 50 | 88.0% | 71.8% | +0.162 | +0.069 to +0.254 | $+80.95 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1692 vs market 0.1738 -> **model is sharper**

## 2:00 left (934 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 885 | 61.2% | 58.8% | +0.025 | +0.001 to +0.048 | $+219.83 | PASSES |
| Lean (bet the side BTC is on now) | 871 | 82.2% | 79.9% | +0.023 | -0.001 to +0.047 | $+198.05 | NO EDGE |
| Edge (model beats the ask by 3c+) | 692 | 23.1% | 21.2% | +0.019 | -0.005 to +0.044 | $+134.56 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 28 | 92.9% | 73.8% | +0.190 | +0.094 to +0.287 | $+53.23 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1287 vs market 0.1278 -> **market is sharper**

## 1:00 left (923 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 697 | 49.2% | 47.8% | +0.014 | -0.010 to +0.038 | $+96.36 | NO EDGE |
| Lean (bet the side BTC is on now) | 592 | 85.3% | 81.5% | +0.038 | +0.010 to +0.066 | $+226.53 | PASSES |
| Edge (model beats the ask by 3c+) | 817 | 15.7% | 12.3% | +0.034 | +0.015 to +0.053 | $+278.79 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0889 vs market 0.0971 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=975, bias $-0.04, sd $0.52 (set BASIS_SD near 1)
- spot at open: n=975, bias $-4.15, sd $21.23 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1138 | 580 | 55% | 57% |
| 60%-70% | 1042 | 622 | 65% | 70% |
| 70%-80% | 863 | 565 | 75% | 80% |
| 80%-90% | 1563 | 690 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 927 | 4437 | 0.1596 | 0.1632 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 975 (927 with decision logging, v16+)
- Markets with a signal: 367
- Alerts attempted: 161 · delivered: 156 · delivery failed: 5
- Simulated fills (quote available, size not verified): 39
- Expired alerts: 117 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 146 markets, would have won 97, +85.50 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 76 markets, would have won 57, +171.88 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 10 markets, would have won 7, +9.56 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 141/156 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 956 · valid comparisons: 907
- Missing/untrusted: 20 sampling gaps (>6s hole or <20 samples), 29 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-3.16, typical gap $4.12, worst $20.80
- Coinbase would have named the wrong winner: 34/907 (3.7%)
- Rounds settling within $10 of the target: 148, wrong winner 33 (22%)
- Rounds settling within $25 of the target: 353, wrong winner 34 (10%)
- Rounds settling within $50 of the target: 559, wrong winner 34 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 156 (goal: 300)
- Simulated paper trades: 39 · no-trade (expired/unconfirmed): 117
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 20/39 = 51% vs break-even 49.0% (price paid + fee)
- Paper P&L after fees: +24.71 at $10 a trade · max drawdown: -60.71

## Ticket speed (measured, not assumed)

- Tickets: 161
- Coinbase trade -> we received it: median 1023 ms (worst 6396)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 240)
- Decision -> Discord accepted: median 1547 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 54/156 | 102 | 0 | +100.89 |
| 10s | 52/156 | 104 | 0 | +71.78 |
| 20s | 45/156 | 111 | 0 | +64.19 |
| 30s | 39/156 | 117 | 0 | +24.71 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 87 · loops: 143505 · loops over 5s: 15 (0.01%)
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

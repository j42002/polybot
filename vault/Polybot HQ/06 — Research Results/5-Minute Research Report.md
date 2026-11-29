---
polybot_auto: true
updated: 2026-11-29 02:54 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-11-29 02:53 UTC | 4979 checkpoints logged | 4779 graded | 1008 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 960 settled rounds observed · 174 alerts (169 delivered) · **47 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 36/940 valid rounds (3.8%) where Coinbase points at the wrong winner · missing 49
2. **Model vs market accuracy (Brier, lower is better):** model 0.1598 vs market 0.1632 on 960 rounds -> model sharper
3. **Simulated profit after fees:** +27.10 on 47 trades of $10 · win rate 51% vs break-even 49%, 95% range per trade -2.77 to +3.92
4. **Quote available at simulated tap (size not verified):** 5s 64/169 · 10s 62/169 · 20s 55/169 · 30s 48/169
5. **Max drawdown:** -60.71
6. **Loop health and missing data:** 90 runs, stalls over 5s 15/148454 loops, longest BTC price gap 21.8s · checks with no market quote 104/4707 (book fallback used 1917) · bad close samples 20 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 47/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 47/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 104/168 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 47 tickets at every delay (right 24/47): 5s +18.96 · 10s +16.80 · 20s +29.27 · 30s +27.10. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 16, of which right 11/16. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (941 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 939 | 66.9% | 64.7% | +0.022 | -0.008 to +0.051 | $+204.71 | NO EDGE |
| Lean (bet the side BTC is on now) | 941 | 67.1% | 67.0% | +0.001 | -0.029 to +0.030 | $+7.90 | NO EDGE |
| Edge (model beats the ask by 3c+) | 491 | 51.1% | 42.8% | +0.083 | +0.043 to +0.123 | $+408.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 236 | 65.7% | 52.2% | +0.135 | +0.074 to +0.196 | $+318.59 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2076 vs market 0.2161 -> **model is sharper**

## 3:30 left (956 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 952 | 66.4% | 63.3% | +0.031 | +0.003 to +0.058 | $+291.38 | PASSES |
| Lean (bet the side BTC is on now) | 956 | 70.2% | 71.0% | -0.008 | -0.036 to +0.020 | $-74.71 | NO EDGE |
| Edge (model beats the ask by 3c+) | 551 | 38.3% | 35.7% | +0.026 | -0.010 to +0.063 | $+144.77 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 117 | 55.6% | 51.8% | +0.037 | -0.051 to +0.126 | $+43.75 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1936 vs market 0.1942 -> **model is sharper**

## 3:00 left (962 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 959 | 65.2% | 62.5% | +0.027 | +0.000 to +0.053 | $+254.51 | PASSES |
| Lean (bet the side BTC is on now) | 960 | 75.2% | 74.1% | +0.011 | -0.016 to +0.037 | $+102.27 | NO EDGE |
| Edge (model beats the ask by 3c+) | 594 | 35.0% | 31.4% | +0.036 | +0.004 to +0.068 | $+214.05 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 55 | 85.5% | 71.9% | +0.136 | +0.040 to +0.232 | $+74.79 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1703 vs market 0.1741 -> **model is sharper**

## 2:00 left (967 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 916 | 61.5% | 58.8% | +0.027 | +0.004 to +0.050 | $+245.94 | PASSES |
| Lean (bet the side BTC is on now) | 901 | 82.4% | 79.9% | +0.024 | +0.001 to +0.048 | $+217.03 | PASSES |
| Edge (model beats the ask by 3c+) | 713 | 23.1% | 21.2% | +0.020 | -0.004 to +0.044 | $+140.85 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 29 | 93.1% | 73.8% | +0.193 | +0.099 to +0.286 | $+55.84 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1279 vs market 0.1271 -> **market is sharper**

## 1:00 left (953 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 718 | 49.2% | 47.9% | +0.013 | -0.010 to +0.036 | $+94.28 | NO EDGE |
| Lean (bet the side BTC is on now) | 608 | 85.4% | 81.6% | +0.038 | +0.011 to +0.065 | $+231.43 | PASSES |
| Edge (model beats the ask by 3c+) | 844 | 15.2% | 12.0% | +0.031 | +0.013 to +0.049 | $+264.20 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0880 vs market 0.0946 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1008, bias $-0.04, sd $0.51 (set BASIS_SD near 1)
- spot at open: n=1008, bias $-4.33, sd $21.01 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1170 | 596 | 55% | 57% |
| 60%-70% | 1073 | 641 | 65% | 70% |
| 70%-80% | 902 | 588 | 75% | 79% |
| 80%-90% | 1623 | 717 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 960 | 4599 | 0.1598 | 0.1632 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1008 (960 with decision logging, v16+)
- Markets with a signal: 386
- Alerts attempted: 174 · delivered: 169 · delivery failed: 5
- Simulated fills (quote available, size not verified): 48
- Expired alerts: 121 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 154 markets, would have won 102, +80.98 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 79 markets, would have won 60, +183.92 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 10 markets, would have won 7, +9.56 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 154/169 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 989 · valid comparisons: 940
- Missing/untrusted: 20 sampling gaps (>6s hole or <20 samples), 29 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-3.30, typical gap $4.16, worst $20.80
- Coinbase would have named the wrong winner: 36/940 (3.8%)
- Rounds settling within $10 of the target: 153, wrong winner 35 (23%)
- Rounds settling within $25 of the target: 369, wrong winner 36 (10%)
- Rounds settling within $50 of the target: 589, wrong winner 36 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 168 (goal: 300)
- Simulated paper trades: 47 · no-trade (expired/unconfirmed): 121
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 24/47 = 51% vs break-even 49.0% (price paid + fee)
- Paper P&L after fees: +27.10 at $10 a trade · max drawdown: -60.71

## Ticket speed (measured, not assumed)

- Tickets: 174
- Coinbase trade -> we received it: median 1044 ms (worst 6396)
- Coinbase request round trip: median 14 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 69 ms (worst 240)
- Decision -> Discord accepted: median 1547 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 63/168 | 105 | 0 | +89.58 |
| 10s | 61/168 | 107 | 0 | +60.22 |
| 20s | 54/168 | 114 | 0 | +60.01 |
| 30s | 47/168 | 121 | 0 | +27.10 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 90 · loops: 148454 · loops over 5s: 15 (0.01%)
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

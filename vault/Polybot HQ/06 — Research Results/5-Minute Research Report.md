---
polybot_auto: true
updated: 2026-11-30 03:56 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-11-30 03:49 UTC | 6393 checkpoints logged | 6146 graded | 1297 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1249 settled rounds observed · 221 alerts (216 delivered) · **70 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 48/1219 valid rounds (3.9%) where Coinbase points at the wrong winner · missing 67
2. **Model vs market accuracy (Brier, lower is better):** model 0.1590 vs market 0.1615 on 1249 rounds -> model sharper
3. **Simulated profit after fees:** -20.87 on 70 trades of $10 · win rate 46% vs break-even 47%, 95% range per trade -3.09 to +2.49
4. **Quote available at simulated tap (size not verified):** 5s 98/216 · 10s 96/216 · 20s 87/216 · 30s 70/216
5. **Max drawdown:** -75.85
6. **Loop health and missing data:** 117 runs, stalls over 5s 19/192997 loops, longest BTC price gap 21.8s · checks with no market quote 150/6121 (book fallback used 2463) · bad close samples 29 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 70/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 70/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 128/216 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 70 tickets at every delay (right 32/70): 5s -49.56 · 10s -51.61 · 20s -40.49 · 30s -20.87. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 28, of which right 19/28. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1203 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1200 | 67.8% | 64.8% | +0.029 | +0.003 to +0.055 | $+351.44 | PASSES |
| Lean (bet the side BTC is on now) | 1203 | 67.2% | 66.9% | +0.002 | -0.024 to +0.028 | $+28.88 | NO EDGE |
| Edge (model beats the ask by 3c+) | 640 | 50.0% | 42.4% | +0.076 | +0.041 to +0.111 | $+484.73 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 317 | 64.4% | 51.5% | +0.129 | +0.076 to +0.182 | $+408.49 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2050 vs market 0.2122 -> **model is sharper**

## 3:30 left (1230 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1223 | 65.0% | 63.6% | +0.014 | -0.010 to +0.039 | $+173.54 | NO EDGE |
| Lean (bet the side BTC is on now) | 1228 | 70.8% | 71.1% | -0.004 | -0.028 to +0.021 | $-46.69 | NO EDGE |
| Edge (model beats the ask by 3c+) | 719 | 38.7% | 36.1% | +0.026 | -0.006 to +0.057 | $+184.90 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 147 | 55.1% | 51.4% | +0.037 | -0.043 to +0.116 | $+54.06 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1898 vs market 0.1905 -> **model is sharper**

## 3:00 left (1238 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1229 | 65.7% | 62.8% | +0.029 | +0.006 to +0.052 | $+354.57 | PASSES |
| Lean (bet the side BTC is on now) | 1231 | 75.0% | 74.3% | +0.006 | -0.017 to +0.030 | $+78.83 | NO EDGE |
| Edge (model beats the ask by 3c+) | 785 | 34.5% | 31.1% | +0.034 | +0.006 to +0.062 | $+267.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 70 | 82.9% | 71.8% | +0.110 | +0.021 to +0.199 | $+77.16 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1686 vs market 0.1716 -> **model is sharper**

## 2:00 left (1247 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1178 | 60.6% | 58.5% | +0.021 | +0.001 to +0.042 | $+248.51 | PASSES |
| Lean (bet the side BTC is on now) | 1153 | 81.7% | 79.8% | +0.019 | -0.002 to +0.040 | $+215.54 | NO EDGE |
| Edge (model beats the ask by 3c+) | 923 | 22.5% | 21.0% | +0.015 | -0.006 to +0.037 | $+142.45 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 38 | 84.2% | 73.3% | +0.109 | -0.007 to +0.225 | $+41.57 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1308 vs market 0.1293 -> **market is sharper**

## 1:00 left (1228 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 928 | 48.5% | 47.2% | +0.013 | -0.007 to +0.034 | $+124.06 | NO EDGE |
| Lean (bet the side BTC is on now) | 775 | 84.8% | 81.2% | +0.036 | +0.012 to +0.060 | $+279.54 | PASSES |
| Edge (model beats the ask by 3c+) | 1080 | 14.3% | 11.6% | +0.026 | +0.011 to +0.042 | $+285.33 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0896 vs market 0.0942 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1297, bias $-0.03, sd $0.45 (set BASIS_SD near 0)
- spot at open: n=1296, bias $-5.32, sd $21.19 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1498 | 755 | 55% | 56% |
| 60%-70% | 1350 | 804 | 65% | 69% |
| 70%-80% | 1126 | 743 | 75% | 80% |
| 80%-90% | 2161 | 932 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1249 | 5966 | 0.159 | 0.1615 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1297 (1249 with decision logging, v16+)
- Markets with a signal: 505
- Alerts attempted: 221 · delivered: 216 · delivery failed: 5
- Simulated fills (quote available, size not verified): 70
- Expired alerts: 146 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 203 markets, would have won 132, +101.19 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 111 markets, would have won 82, +239.96 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 13 markets, would have won 10, +20.79 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 196/216 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1286 · valid comparisons: 1219
- Missing/untrusted: 29 sampling gaps (>6s hole or <20 samples), 38 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.65, typical gap $4.96, worst $23.86
- Coinbase would have named the wrong winner: 48/1219 (3.9%)
- Rounds settling within $10 of the target: 184, wrong winner 47 (26%)
- Rounds settling within $25 of the target: 461, wrong winner 48 (10%)
- Rounds settling within $50 of the target: 754, wrong winner 48 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 216 (goal: 300)
- Simulated paper trades: 70 · no-trade (expired/unconfirmed): 146
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 32/70 = 46% vs break-even 47.2% (price paid + fee)
- Paper P&L after fees: -20.87 at $10 a trade · max drawdown: -75.85

## Ticket speed (measured, not assumed)

- Tickets: 221
- Coinbase trade -> we received it: median 1022 ms (worst 9865)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 240)
- Decision -> Discord accepted: median 1541 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 98/216 | 118 | 0 | +53.06 |
| 10s | 96/216 | 120 | 0 | +23.81 |
| 20s | 87/216 | 129 | 0 | +43.24 |
| 30s | 70/216 | 146 | 0 | -20.87 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 117 · loops: 192997 · loops over 5s: 19 (0.01%)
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

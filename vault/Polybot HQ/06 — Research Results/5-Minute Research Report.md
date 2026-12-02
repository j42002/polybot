---
polybot_auto: true
updated: 2026-12-02 01:30 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-02 01:02 UTC | 8937 checkpoints logged | 8638 graded | 1819 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1771 settled rounds observed · 305 alerts (299 delivered) · **97 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 64/1725 valid rounds (3.7%) where Coinbase points at the wrong winner · missing 97
2. **Model vs market accuracy (Brier, lower is better):** model 0.1564 vs market 0.1584 on 1771 rounds -> model sharper
3. **Simulated profit after fees:** -114.66 on 97 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.50 to +1.13
4. **Quote available at simulated tap (size not verified):** 5s 150/299 · 10s 141/299 · 20s 127/299 · 30s 97/299
5. **Max drawdown:** -167.79
6. **Loop health and missing data:** 166 runs, stalls over 5s 20/273836 loops, longest BTC price gap 21.8s · checks with no market quote 199/8665 (book fallback used 3558) · bad close samples 38 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 97/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 97/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 176/298 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 97 tickets at every delay (right 41/97): 5s -132.82 · 10s -134.80 · 20s -127.62 · 30s -114.66. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 53, of which right 33/53. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1677 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1674 | 67.6% | 65.6% | +0.020 | -0.002 to +0.042 | $+334.33 | NO EDGE |
| Lean (bet the side BTC is on now) | 1677 | 67.4% | 67.7% | -0.003 | -0.025 to +0.019 | $-45.31 | NO EDGE |
| Edge (model beats the ask by 3c+) | 909 | 46.9% | 40.9% | +0.060 | +0.031 to +0.089 | $+544.10 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 408 | 63.5% | 51.7% | +0.118 | +0.071 to +0.165 | $+481.49 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2093 -> **model is sharper**

## 3:30 left (1742 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1734 | 65.6% | 64.4% | +0.012 | -0.009 to +0.032 | $+203.34 | NO EDGE |
| Lean (bet the side BTC is on now) | 1740 | 71.8% | 71.9% | -0.001 | -0.021 to +0.019 | $-17.46 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1033 | 37.4% | 34.5% | +0.029 | +0.003 to +0.055 | $+300.17 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 194 | 55.7% | 50.8% | +0.049 | -0.020 to +0.117 | $+94.54 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1855 vs market 0.1861 -> **model is sharper**

## 3:00 left (1747 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1734 | 67.4% | 63.5% | +0.038 | +0.019 to +0.057 | $+662.26 | PASSES |
| Lean (bet the side BTC is on now) | 1736 | 75.6% | 75.2% | +0.004 | -0.015 to +0.024 | $+77.92 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1124 | 33.0% | 29.9% | +0.031 | +0.009 to +0.054 | $+353.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 96 | 86.5% | 71.9% | +0.146 | +0.076 to +0.215 | $+139.91 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1643 vs market 0.1664 -> **model is sharper**

## 2:00 left (1749 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1630 | 60.2% | 58.6% | +0.017 | -0.001 to +0.034 | $+271.66 | NO EDGE |
| Lean (bet the side BTC is on now) | 1594 | 81.5% | 80.2% | +0.012 | -0.005 to +0.030 | $+198.35 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1315 | 21.4% | 20.0% | +0.015 | -0.003 to +0.032 | $+191.38 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 48 | 87.5% | 72.7% | +0.148 | +0.053 to +0.242 | $+70.91 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1275 -> **market is sharper**

## 1:00 left (1723 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1281 | 48.4% | 45.7% | +0.027 | +0.010 to +0.044 | $+349.80 | PASSES |
| Lean (bet the side BTC is on now) | 1053 | 85.0% | 81.4% | +0.036 | +0.015 to +0.057 | $+380.20 | PASSES |
| Edge (model beats the ask by 3c+) | 1537 | 14.1% | 11.3% | +0.027 | +0.015 to +0.040 | $+420.37 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0873 vs market 0.0916 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1819, bias $-0.02, sd $0.38 (set BASIS_SD near 0)
- spot at open: n=1818, bias $-5.85, sd $22.25 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2031 | 1028 | 55% | 55% |
| 60%-70% | 1871 | 1112 | 65% | 69% |
| 70%-80% | 1579 | 1038 | 75% | 81% |
| 80%-90% | 3146 | 1345 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1771 | 8458 | 0.1564 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1819 (1771 with decision logging, v16+)
- Markets with a signal: 664
- Alerts attempted: 305 · delivered: 299 · delivery failed: 6
- Simulated fills (quote available, size not verified): 97
- Expired alerts: 202 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 257 markets, would have won 168, +133.65 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 141 markets, would have won 110, +351.53 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 17 markets, would have won 12, +15.00 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 266/299 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1822 · valid comparisons: 1725
- Missing/untrusted: 38 sampling gaps (>6s hole or <20 samples), 59 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.02, typical gap $5.08, worst $23.86
- Coinbase would have named the wrong winner: 64/1725 (3.7%)
- Rounds settling within $10 of the target: 233, wrong winner 60 (26%)
- Rounds settling within $25 of the target: 587, wrong winner 64 (11%)
- Rounds settling within $50 of the target: 996, wrong winner 64 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 299 (goal: 300)
- Simulated paper trades: 97 · no-trade (expired/unconfirmed): 202
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 41/97 = 42% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -114.66 at $10 a trade · max drawdown: -167.79

## Ticket speed (measured, not assumed)

- Tickets: 305
- Coinbase trade -> we received it: median 1023 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1556 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 150/299 | 149 | 0 | -25.17 |
| 10s | 141/299 | 158 | 0 | -60.28 |
| 20s | 127/299 | 172 | 0 | -55.45 |
| 30s | 97/299 | 202 | 0 | -114.66 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 166 · loops: 273836 · loops over 5s: 20 (0.01%)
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

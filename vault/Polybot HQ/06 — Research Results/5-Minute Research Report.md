---
polybot_auto: true
updated: 2026-12-02 11:11 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-02 11:10 UTC | 9513 checkpoints logged | 9197 graded | 1937 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1889 settled rounds observed · 314 alerts (308 delivered) · **99 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 67/1839 valid rounds (3.6%) where Coinbase points at the wrong winner · missing 104
2. **Model vs market accuracy (Brier, lower is better):** model 0.1556 vs market 0.1572 on 1889 rounds -> model sharper
3. **Simulated profit after fees:** -135.99 on 99 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.66 to +0.91
4. **Quote available at simulated tap (size not verified):** 5s 153/308 · 10s 144/308 · 20s 130/308 · 30s 99/308
5. **Max drawdown:** -184.12
6. **Loop health and missing data:** 177 runs, stalls over 5s 20/291986 loops, longest BTC price gap 21.8s · checks with no market quote 219/9241 (book fallback used 3828) · bad close samples 41 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 99/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 99/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 183/308 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 99 tickets at every delay (right 41/99): 5s -154.02 · 10s -156.00 · 20s -148.82 · 30s -135.99. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 54, of which right 34/54. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1778 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1775 | 67.7% | 65.7% | +0.020 | -0.001 to +0.041 | $+351.88 | NO EDGE |
| Lean (bet the side BTC is on now) | 1778 | 67.8% | 67.9% | -0.001 | -0.022 to +0.020 | $-12.54 | NO EDGE |
| Edge (model beats the ask by 3c+) | 961 | 45.7% | 40.3% | +0.054 | +0.026 to +0.082 | $+521.92 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 425 | 62.6% | 51.6% | +0.110 | +0.065 to +0.156 | $+468.45 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2025 vs market 0.2074 -> **model is sharper**

## 3:30 left (1858 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1849 | 65.5% | 64.5% | +0.011 | -0.009 to +0.030 | $+201.77 | NO EDGE |
| Lean (bet the side BTC is on now) | 1855 | 72.2% | 72.2% | +0.001 | -0.019 to +0.020 | $+10.19 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1104 | 36.5% | 33.8% | +0.027 | +0.002 to +0.052 | $+298.16 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 202 | 55.0% | 50.6% | +0.044 | -0.023 to +0.111 | $+88.41 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1840 vs market 0.1844 -> **model is sharper**

## 3:00 left (1863 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1847 | 67.0% | 63.6% | +0.034 | +0.016 to +0.053 | $+633.14 | PASSES |
| Lean (bet the side BTC is on now) | 1849 | 76.1% | 75.4% | +0.008 | -0.011 to +0.026 | $+143.17 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1212 | 32.6% | 29.5% | +0.031 | +0.009 to +0.053 | $+374.95 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 99 | 86.9% | 71.9% | +0.150 | +0.082 to +0.217 | $+148.41 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1636 vs market 0.1653 -> **model is sharper**

## 2:00 left (1863 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1734 | 60.1% | 58.4% | +0.017 | +0.000 to +0.034 | $+300.00 | PASSES |
| Lean (bet the side BTC is on now) | 1693 | 81.6% | 80.4% | +0.013 | -0.005 to +0.030 | $+214.80 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1405 | 20.7% | 19.6% | +0.011 | -0.006 to +0.028 | $+152.58 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 51 | 86.3% | 72.5% | +0.137 | +0.041 to +0.234 | $+70.08 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1286 vs market 0.1268 -> **market is sharper**

## 1:00 left (1835 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1358 | 48.5% | 45.9% | +0.026 | +0.010 to +0.043 | $+359.02 | PASSES |
| Lean (bet the side BTC is on now) | 1113 | 84.8% | 81.4% | +0.034 | +0.014 to +0.054 | $+380.99 | PASSES |
| Edge (model beats the ask by 3c+) | 1641 | 14.1% | 11.4% | +0.027 | +0.015 to +0.039 | $+443.79 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0872 vs market 0.0910 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1937, bias $-0.02, sd $0.37 (set BASIS_SD near 0)
- spot at open: n=1936, bias $-5.61, sd $22.00 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2145 | 1085 | 55% | 56% |
| 60%-70% | 1989 | 1181 | 65% | 70% |
| 70%-80% | 1674 | 1104 | 75% | 81% |
| 80%-90% | 3378 | 1440 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1889 | 9017 | 0.1556 | 0.1572 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1937 (1889 with decision logging, v16+)
- Markets with a signal: 693
- Alerts attempted: 314 · delivered: 308 · delivery failed: 6
- Simulated fills (quote available, size not verified): 99
- Expired alerts: 209 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 270 markets, would have won 174, +121.44 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 148 markets, would have won 112, +332.62 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 275/308 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1943 · valid comparisons: 1839
- Missing/untrusted: 41 sampling gaps (>6s hole or <20 samples), 63 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.83, typical gap $5.08, worst $23.86
- Coinbase would have named the wrong winner: 67/1839 (3.6%)
- Rounds settling within $10 of the target: 248, wrong winner 63 (25%)
- Rounds settling within $25 of the target: 616, wrong winner 67 (11%)
- Rounds settling within $50 of the target: 1053, wrong winner 67 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 308 (goal: 300)
- Simulated paper trades: 99 · no-trade (expired/unconfirmed): 209
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 41/99 = 41% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -135.99 at $10 a trade · max drawdown: -184.12

## Ticket speed (measured, not assumed)

- Tickets: 314
- Coinbase trade -> we received it: median 1023 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1563 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 153/308 | 155 | 0 | -31.94 |
| 10s | 144/308 | 164 | 0 | -67.05 |
| 20s | 130/308 | 178 | 0 | -62.22 |
| 30s | 99/308 | 209 | 0 | -135.99 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 177 · loops: 291986 · loops over 5s: 20 (0.01%)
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

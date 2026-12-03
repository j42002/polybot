---
polybot_auto: true
updated: 2026-12-03 02:32 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-03 02:10 UTC | 10353 checkpoints logged | 10001 graded | 2109 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2061 settled rounds observed · 328 alerts (322 delivered) · **104 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 75/2009 valid rounds (3.7%) where Coinbase points at the wrong winner · missing 110
2. **Model vs market accuracy (Brier, lower is better):** model 0.1567 vs market 0.1587 on 2061 rounds -> model sharper
3. **Simulated profit after fees:** -150.13 on 104 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.65 to +0.77
4. **Quote available at simulated tap (size not verified):** 5s 162/322 · 10s 153/322 · 20s 137/322 · 30s 104/322
5. **Max drawdown:** -207.79
6. **Loop health and missing data:** 193 runs, stalls over 5s 20/318386 loops, longest BTC price gap 21.8s · checks with no market quote 256/10081 (book fallback used 4131) · bad close samples 42 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 104/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 104/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 192/322 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 104 tickets at every delay (right 43/104): 5s -166.12 · 10s -168.21 · 20s -162.96 · 30s -150.13. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 58, of which right 38/58. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1934 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1931 | 67.3% | 65.8% | +0.015 | -0.005 to +0.035 | $+291.69 | NO EDGE |
| Lean (bet the side BTC is on now) | 1934 | 67.4% | 68.1% | -0.007 | -0.027 to +0.014 | $-125.77 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1028 | 45.5% | 39.8% | +0.057 | +0.030 to +0.084 | $+585.66 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 444 | 62.8% | 51.4% | +0.114 | +0.069 to +0.159 | $+506.30 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2089 -> **model is sharper**

## 3:30 left (2019 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2010 | 66.2% | 64.6% | +0.016 | -0.003 to +0.034 | $+312.03 | NO EDGE |
| Lean (bet the side BTC is on now) | 2016 | 72.3% | 72.2% | +0.001 | -0.018 to +0.020 | $+19.37 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1191 | 36.7% | 33.4% | +0.033 | +0.009 to +0.057 | $+393.20 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 217 | 56.7% | 50.7% | +0.060 | -0.004 to +0.125 | $+130.88 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1858 -> **model is sharper**

## 3:00 left (2024 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2006 | 67.1% | 63.9% | +0.032 | +0.015 to +0.050 | $+647.86 | PASSES |
| Lean (bet the side BTC is on now) | 2009 | 75.8% | 75.6% | +0.001 | -0.016 to +0.019 | $+27.89 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1310 | 32.2% | 29.1% | +0.032 | +0.010 to +0.053 | $+413.21 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 103 | 86.4% | 71.9% | +0.145 | +0.078 to +0.212 | $+149.43 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1644 vs market 0.1660 -> **model is sharper**

## 2:00 left (2027 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1887 | 60.1% | 58.7% | +0.014 | -0.002 to +0.030 | $+265.97 | NO EDGE |
| Lean (bet the side BTC is on now) | 1845 | 81.4% | 80.6% | +0.007 | -0.009 to +0.024 | $+132.93 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1542 | 20.8% | 19.5% | +0.013 | -0.003 to +0.029 | $+202.52 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 57 | 86.0% | 72.4% | +0.136 | +0.044 to +0.228 | $+77.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1303 vs market 0.1289 -> **market is sharper**

## 1:00 left (1997 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1475 | 48.3% | 45.8% | +0.026 | +0.010 to +0.042 | $+378.99 | PASSES |
| Lean (bet the side BTC is on now) | 1212 | 84.8% | 81.3% | +0.035 | +0.016 to +0.055 | $+428.57 | PASSES |
| Edge (model beats the ask by 3c+) | 1790 | 14.1% | 11.4% | +0.027 | +0.015 to +0.039 | $+482.18 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0889 vs market 0.0927 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2109, bias $-0.02, sd $0.36 (set BASIS_SD near 0)
- spot at open: n=2108, bias $-5.48, sd $21.88 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2320 | 1174 | 55% | 56% |
| 60%-70% | 2165 | 1292 | 65% | 69% |
| 70%-80% | 1827 | 1209 | 75% | 81% |
| 80%-90% | 3678 | 1573 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2061 | 9821 | 0.1567 | 0.1587 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2109 (2061 with decision logging, v16+)
- Markets with a signal: 732
- Alerts attempted: 328 · delivered: 322 · delivery failed: 6
- Simulated fills (quote available, size not verified): 104
- Expired alerts: 218 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 292 markets, would have won 190, +159.17 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 154 markets, would have won 118, +361.35 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 289/322 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2119 · valid comparisons: 2009
- Missing/untrusted: 42 sampling gaps (>6s hole or <20 samples), 68 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.62, typical gap $5.08, worst $23.86
- Coinbase would have named the wrong winner: 75/2009 (3.7%)
- Rounds settling within $10 of the target: 272, wrong winner 70 (26%)
- Rounds settling within $25 of the target: 672, wrong winner 75 (11%)
- Rounds settling within $50 of the target: 1147, wrong winner 75 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 322 (goal: 300)
- Simulated paper trades: 104 · no-trade (expired/unconfirmed): 218
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 43/104 = 41% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -150.13 at $10 a trade · max drawdown: -207.79

## Ticket speed (measured, not assumed)

- Tickets: 328
- Coinbase trade -> we received it: median 1005 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 278)
- Decision -> Discord accepted: median 1571 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 162/322 | 160 | 0 | +5.56 |
| 10s | 153/322 | 169 | 0 | -29.66 |
| 20s | 137/322 | 185 | 0 | -55.39 |
| 30s | 104/322 | 218 | 0 | -150.13 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 193 · loops: 318386 · loops over 5s: 20 (0.01%)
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

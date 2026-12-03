---
polybot_auto: true
updated: 2026-12-03 06:08 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-03 05:58 UTC | 10560 checkpoints logged | 10209 graded | 2152 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2104 settled rounds observed · 333 alerts (327 delivered) · **104 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 75/2049 valid rounds (3.7%) where Coinbase points at the wrong winner · missing 114
2. **Model vs market accuracy (Brier, lower is better):** model 0.1562 vs market 0.1580 on 2104 rounds -> model sharper
3. **Simulated profit after fees:** -150.13 on 104 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.65 to +0.77
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 104 trades at the live 0.11 coefficient -159.03 · zero fee -93.85. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 165/327 · 10s 155/327 · 20s 138/327 · 30s 104/327
5. **Max drawdown:** -207.79
6. **Loop health and missing data:** 197 runs, stalls over 5s 20/324986 loops, longest BTC price gap 21.8s · checks with no market quote 258/10288 (book fallback used 4226) · bad close samples 43 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 104/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 104/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 193/326 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 104 tickets at every delay (right 43/104): 5s -166.12 · 10s -168.21 · 20s -162.96 · 30s -150.13. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 60, of which right 39/60. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1974 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1971 | 67.4% | 65.9% | +0.016 | -0.004 to +0.036 | $+308.61 | NO EDGE |
| Lean (bet the side BTC is on now) | 1974 | 67.5% | 68.1% | -0.006 | -0.026 to +0.014 | $-125.14 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1047 | 45.2% | 39.6% | +0.055 | +0.029 to +0.082 | $+580.26 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 446 | 62.8% | 51.5% | +0.113 | +0.069 to +0.158 | $+505.15 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2032 vs market 0.2086 -> **model is sharper**

## 3:30 left (2061 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2052 | 66.1% | 64.6% | +0.015 | -0.004 to +0.033 | $+297.54 | NO EDGE |
| Lean (bet the side BTC is on now) | 2058 | 72.4% | 72.2% | +0.002 | -0.017 to +0.020 | $+37.02 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1216 | 36.6% | 33.3% | +0.033 | +0.009 to +0.057 | $+400.24 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 223 | 56.5% | 50.7% | +0.058 | -0.005 to +0.122 | $+130.38 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1838 vs market 0.1852 -> **model is sharper**

## 3:00 left (2067 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2048 | 67.1% | 64.0% | +0.031 | +0.014 to +0.049 | $+642.89 | PASSES |
| Lean (bet the side BTC is on now) | 2051 | 75.9% | 75.7% | +0.002 | -0.015 to +0.020 | $+43.17 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1342 | 31.8% | 29.0% | +0.029 | +0.008 to +0.049 | $+383.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 104 | 86.5% | 71.9% | +0.146 | +0.080 to +0.213 | $+152.04 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1637 vs market 0.1649 -> **model is sharper**

## 2:00 left (2069 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1923 | 60.2% | 58.8% | +0.014 | -0.002 to +0.030 | $+262.33 | NO EDGE |
| Lean (bet the side BTC is on now) | 1880 | 81.4% | 80.6% | +0.008 | -0.008 to +0.025 | $+151.67 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1577 | 20.7% | 19.5% | +0.013 | -0.003 to +0.029 | $+200.48 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 57 | 86.0% | 72.4% | +0.136 | +0.044 to +0.228 | $+77.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1298 vs market 0.1284 -> **market is sharper**

## 1:00 left (2038 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1503 | 48.3% | 45.7% | +0.026 | +0.010 to +0.041 | $+387.15 | PASSES |
| Lean (bet the side BTC is on now) | 1231 | 84.7% | 81.3% | +0.035 | +0.016 to +0.054 | $+427.85 | PASSES |
| Edge (model beats the ask by 3c+) | 1829 | 14.1% | 11.4% | +0.027 | +0.015 to +0.038 | $+488.21 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0886 vs market 0.0922 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2152, bias $-0.02, sd $0.35 (set BASIS_SD near 0)
- spot at open: n=2151, bias $-5.50, sd $21.87 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2369 | 1200 | 55% | 56% |
| 60%-70% | 2207 | 1323 | 65% | 69% |
| 70%-80% | 1863 | 1230 | 75% | 81% |
| 80%-90% | 3759 | 1606 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2104 | 10029 | 0.1562 | 0.158 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2152 (2104 with decision logging, v16+)
- Markets with a signal: 741
- Alerts attempted: 333 · delivered: 327 · delivery failed: 6
- Simulated fills (quote available, size not verified): 104
- Expired alerts: 223 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 295 markets, would have won 192, +161.31 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 155 markets, would have won 119, +366.52 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 294/327 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2163 · valid comparisons: 2049
- Missing/untrusted: 43 sampling gaps (>6s hole or <20 samples), 71 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.55, typical gap $5.07, worst $23.86
- Coinbase would have named the wrong winner: 75/2049 (3.7%)
- Rounds settling within $10 of the target: 274, wrong winner 70 (26%)
- Rounds settling within $25 of the target: 681, wrong winner 75 (11%)
- Rounds settling within $50 of the target: 1165, wrong winner 75 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 326 (goal: 300)
- Simulated paper trades: 104 · no-trade (expired/unconfirmed): 222
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 43/104 = 41% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -150.13 at $10 a trade · max drawdown: -207.79

## Ticket speed (measured, not assumed)

- Tickets: 333
- Coinbase trade -> we received it: median 1011 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1569 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 164/326 | 162 | 0 | +10.07 |
| 10s | 154/326 | 172 | 0 | -14.60 |
| 20s | 138/326 | 188 | 0 | -40.33 |
| 30s | 104/326 | 222 | 0 | -150.13 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 197 · loops: 324986 · loops over 5s: 20 (0.01%)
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

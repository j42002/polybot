# polybot report

Updated 2026-12-07 05:45 UTC | 15739 checkpoints logged | 15150 graded | 3204 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3156 settled rounds observed · 485 alerts (478 delivered) · **125 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 86/3019 valid rounds (2.8%) where Coinbase points at the wrong winner · missing 253
2. **Model vs market accuracy (Brier, lower is better):** model 0.1547 vs market 0.1583 on 3156 rounds -> model sharper
3. **Simulated profit after fees:** -170.51 on 125 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.39 to +0.66
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 125 trades at the live 0.11 coefficient -181.21 · zero fee -102.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 217/478 · 10s 204/478 · 20s 173/478 · 30s 125/478
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 298 runs, stalls over 5s 23/491627 loops, longest BTC price gap 21.8s · checks with no market quote 476/15467 (book fallback used 5965) · bad close samples 63 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 125/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 125/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 287/477 delivered alerts (60%) vs average break-even 50% at the alert price.
- Same 125 tickets at every delay (right 52/125): 5s -186.42 · 10s -191.62 · 20s -176.37 · 30s -170.51. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 92, of which right 63/92. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2896 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2859 | 66.8% | 65.4% | +0.015 | -0.002 to +0.032 | $+422.81 | NO EDGE |
| Lean (bet the side BTC is on now) | 2862 | 68.1% | 67.6% | +0.005 | -0.012 to +0.022 | $+142.17 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1484 | 45.6% | 38.9% | +0.067 | +0.044 to +0.089 | $+990.46 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 615 | 62.9% | 50.6% | +0.123 | +0.085 to +0.161 | $+756.31 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2101 -> **model is sharper**

## 3:30 left (3058 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3010 | 66.0% | 64.3% | +0.017 | +0.002 to +0.033 | $+516.15 | PASSES |
| Lean (bet the side BTC is on now) | 3016 | 72.7% | 71.7% | +0.010 | -0.005 to +0.026 | $+309.20 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1761 | 37.9% | 33.4% | +0.045 | +0.025 to +0.065 | $+795.59 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 339 | 61.9% | 51.3% | +0.107 | +0.057 to +0.157 | $+361.74 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1833 vs market 0.1873 -> **model is sharper**

## 3:00 left (3082 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3021 | 67.3% | 64.0% | +0.033 | +0.018 to +0.047 | $+987.57 | PASSES |
| Lean (bet the side BTC is on now) | 3025 | 76.0% | 75.3% | +0.007 | -0.008 to +0.021 | $+197.47 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1955 | 31.9% | 28.5% | +0.034 | +0.017 to +0.051 | $+662.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 127 | 87.4% | 72.1% | +0.153 | +0.094 to +0.212 | $+194.17 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1640 vs market 0.1662 -> **model is sharper**

## 2:00 left (3079 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2839 | 60.8% | 59.3% | +0.014 | +0.001 to +0.028 | $+405.00 | PASSES |
| Lean (bet the side BTC is on now) | 2784 | 82.1% | 80.3% | +0.018 | +0.004 to +0.031 | $+493.17 | PASSES |
| Edge (model beats the ask by 3c+) | 2319 | 20.7% | 19.4% | +0.014 | +0.000 to +0.027 | $+314.12 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 81 | 88.9% | 72.6% | +0.163 | +0.093 to +0.232 | $+131.75 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1282 vs market 0.1277 -> **market is sharper**

## 1:00 left (3035 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2215 | 49.1% | 45.9% | +0.032 | +0.020 to +0.045 | $+716.13 | PASSES |
| Lean (bet the side BTC is on now) | 1815 | 86.4% | 81.4% | +0.050 | +0.035 to +0.066 | $+914.95 | PASSES |
| Edge (model beats the ask by 3c+) | 2672 | 14.7% | 11.7% | +0.030 | +0.020 to +0.039 | $+791.09 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0825 vs market 0.0894 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3173, bias $-0.01, sd $0.29 (set BASIS_SD near 0)
- spot at open: n=3172, bias $-4.74, sd $38.48 (set BASIS_SD near 38)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3691 | 1869 | 55% | 57% |
| 60%-70% | 3322 | 2008 | 65% | 71% |
| 70%-80% | 2734 | 1817 | 75% | 82% |
| 80%-90% | 5392 | 2395 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3156 | 14970 | 0.1547 | 0.1583 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3204 (3156 with decision logging, v16+)
- Markets with a signal: 1053
- Alerts attempted: 485 · delivered: 478 · delivery failed: 7
- Simulated fills (quote available, size not verified): 125
- Expired alerts: 353 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 412 markets, would have won 278, +335.01 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 211 markets, would have won 167, +568.27 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 19 markets, would have won 13, +14.66 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 438/478 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3272 · valid comparisons: 3019
- Missing/untrusted: 63 sampling gaps (>6s hole or <20 samples), 158 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-4.21, typical gap $8.58, worst $359.05
- Coinbase would have named the wrong winner: 86/3019 (2.8%)
- Rounds settling within $10 of the target: 321, wrong winner 80 (25%)
- Rounds settling within $25 of the target: 806, wrong winner 86 (11%)
- Rounds settling within $50 of the target: 1407, wrong winner 86 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 477 (goal: 300)
- Simulated paper trades: 125 · no-trade (expired/unconfirmed): 352
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 52/125 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -170.51 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 485
- Coinbase trade -> we received it: median 990 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1577 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 217/477 | 260 | 0 | +175.56 |
| 10s | 204/477 | 273 | 0 | +138.77 |
| 20s | 173/477 | 304 | 0 | -14.01 |
| 30s | 125/477 | 352 | 0 | -170.51 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 298 · loops: 491627 · loops over 5s: 23 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

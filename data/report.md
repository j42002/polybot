# polybot report

Updated 2026-12-07 06:42 UTC | 15789 checkpoints logged | 15199 graded | 3214 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3166 settled rounds observed · 486 alerts (479 delivered) · **125 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 87/3028 valid rounds (2.9%) where Coinbase points at the wrong winner · missing 255
2. **Model vs market accuracy (Brier, lower is better):** model 0.1548 vs market 0.1584 on 3166 rounds -> model sharper
3. **Simulated profit after fees:** -170.51 on 125 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.39 to +0.66
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 125 trades at the live 0.11 coefficient -181.21 · zero fee -102.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 217/479 · 10s 204/479 · 20s 173/479 · 30s 125/479
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 299 runs, stalls over 5s 23/493277 loops, longest BTC price gap 21.8s · checks with no market quote 476/15517 (book fallback used 5965) · bad close samples 63 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 125/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 125/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 288/478 delivered alerts (60%) vs average break-even 50% at the alert price.
- Same 125 tickets at every delay (right 52/125): 5s -186.42 · 10s -191.62 · 20s -176.37 · 30s -170.51. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 92, of which right 63/92. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2906 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2869 | 66.8% | 65.4% | +0.014 | -0.002 to +0.031 | $+409.34 | NO EDGE |
| Lean (bet the side BTC is on now) | 2872 | 68.0% | 67.6% | +0.004 | -0.012 to +0.021 | $+128.70 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1488 | 45.7% | 38.9% | +0.068 | +0.045 to +0.091 | $+1010.97 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 617 | 63.0% | 50.7% | +0.124 | +0.086 to +0.162 | $+763.67 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2104 -> **model is sharper**

## 3:30 left (3068 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3020 | 66.0% | 64.3% | +0.017 | +0.002 to +0.032 | $+516.79 | PASSES |
| Lean (bet the side BTC is on now) | 3026 | 72.7% | 71.7% | +0.010 | -0.006 to +0.025 | $+298.34 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1765 | 37.9% | 33.4% | +0.045 | +0.025 to +0.065 | $+794.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 339 | 61.9% | 51.3% | +0.107 | +0.057 to +0.157 | $+361.74 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1834 vs market 0.1873 -> **model is sharper**

## 3:00 left (3092 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3031 | 67.3% | 64.0% | +0.033 | +0.018 to +0.047 | $+988.70 | PASSES |
| Lean (bet the side BTC is on now) | 3035 | 76.0% | 75.3% | +0.006 | -0.008 to +0.021 | $+191.82 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1964 | 31.8% | 28.5% | +0.033 | +0.016 to +0.050 | $+648.71 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 127 | 87.4% | 72.1% | +0.153 | +0.094 to +0.212 | $+194.17 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1641 vs market 0.1662 -> **model is sharper**

## 2:00 left (3089 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2849 | 60.8% | 59.3% | +0.014 | +0.001 to +0.028 | $+409.81 | PASSES |
| Lean (bet the side BTC is on now) | 2794 | 82.1% | 80.3% | +0.018 | +0.004 to +0.031 | $+492.80 | PASSES |
| Edge (model beats the ask by 3c+) | 2328 | 20.7% | 19.4% | +0.014 | +0.000 to +0.027 | $+317.80 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 81 | 88.9% | 72.6% | +0.163 | +0.093 to +0.232 | $+131.75 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1283 vs market 0.1279 -> **market is sharper**

## 1:00 left (3044 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2221 | 49.2% | 45.9% | +0.033 | +0.020 to +0.046 | $+727.43 | PASSES |
| Lean (bet the side BTC is on now) | 1821 | 86.4% | 81.4% | +0.050 | +0.035 to +0.065 | $+910.18 | PASSES |
| Edge (model beats the ask by 3c+) | 2681 | 14.7% | 11.7% | +0.030 | +0.020 to +0.039 | $+793.84 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0826 vs market 0.0895 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3183, bias $-0.01, sd $0.29 (set BASIS_SD near 0)
- spot at open: n=3182, bias $-4.71, sd $38.45 (set BASIS_SD near 38)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3708 | 1876 | 55% | 57% |
| 60%-70% | 3331 | 2016 | 65% | 71% |
| 70%-80% | 2746 | 1825 | 75% | 82% |
| 80%-90% | 5403 | 2400 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3166 | 15019 | 0.1548 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3214 (3166 with decision logging, v16+)
- Markets with a signal: 1055
- Alerts attempted: 486 · delivered: 479 · delivery failed: 7
- Simulated fills (quote available, size not verified): 125
- Expired alerts: 354 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 413 markets, would have won 279, +338.10 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 211 markets, would have won 167, +568.27 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 19 markets, would have won 13, +14.66 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 439/479 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3283 · valid comparisons: 3028
- Missing/untrusted: 63 sampling gaps (>6s hole or <20 samples), 160 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-4.22, typical gap $8.58, worst $359.05
- Coinbase would have named the wrong winner: 87/3028 (2.9%)
- Rounds settling within $10 of the target: 323, wrong winner 81 (25%)
- Rounds settling within $25 of the target: 809, wrong winner 87 (11%)
- Rounds settling within $50 of the target: 1411, wrong winner 87 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 478 (goal: 300)
- Simulated paper trades: 125 · no-trade (expired/unconfirmed): 353
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 52/125 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -170.51 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 486
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1579 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 217/478 | 261 | 0 | +175.56 |
| 10s | 204/478 | 274 | 0 | +138.77 |
| 20s | 173/478 | 305 | 0 | -14.01 |
| 30s | 125/478 | 353 | 0 | -170.51 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 299 · loops: 493277 · loops over 5s: 23 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

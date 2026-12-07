# polybot report

Updated 2026-12-07 07:38 UTC | 15842 checkpoints logged | 15254 graded | 3225 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3177 settled rounds observed · 487 alerts (480 delivered) · **125 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 87/3039 valid rounds (2.9%) where Coinbase points at the wrong winner · missing 255
2. **Model vs market accuracy (Brier, lower is better):** model 0.1548 vs market 0.1586 on 3177 rounds -> model sharper
3. **Simulated profit after fees:** -170.51 on 125 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.39 to +0.66
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 125 trades at the live 0.11 coefficient -181.21 · zero fee -102.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 217/480 · 10s 204/480 · 20s 173/480 · 30s 125/480
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 300 runs, stalls over 5s 23/494927 loops, longest BTC price gap 21.8s · checks with no market quote 476/15570 (book fallback used 5965) · bad close samples 63 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 125/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 125/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 289/479 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 125 tickets at every delay (right 52/125): 5s -186.42 · 10s -191.62 · 20s -176.37 · 30s -170.51. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 92, of which right 63/92. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2917 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2880 | 66.8% | 65.4% | +0.015 | -0.002 to +0.031 | $+421.55 | NO EDGE |
| Lean (bet the side BTC is on now) | 2883 | 68.0% | 67.6% | +0.004 | -0.013 to +0.020 | $+102.82 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1495 | 45.7% | 38.8% | +0.069 | +0.046 to +0.091 | $+1024.88 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 617 | 63.0% | 50.7% | +0.124 | +0.086 to +0.162 | $+763.67 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2106 -> **model is sharper**

## 3:30 left (3079 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3031 | 66.1% | 64.3% | +0.017 | +0.002 to +0.033 | $+526.76 | PASSES |
| Lean (bet the side BTC is on now) | 3037 | 72.6% | 71.7% | +0.009 | -0.006 to +0.025 | $+282.42 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1772 | 38.0% | 33.4% | +0.046 | +0.026 to +0.066 | $+812.42 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 341 | 62.2% | 51.3% | +0.108 | +0.058 to +0.158 | $+369.09 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1835 vs market 0.1875 -> **model is sharper**

## 3:00 left (3103 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3042 | 67.3% | 64.0% | +0.033 | +0.019 to +0.047 | $+1001.57 | PASSES |
| Lean (bet the side BTC is on now) | 3046 | 75.9% | 75.4% | +0.005 | -0.009 to +0.020 | $+161.72 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1973 | 31.8% | 28.4% | +0.034 | +0.017 to +0.051 | $+667.89 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 128 | 87.5% | 72.1% | +0.154 | +0.095 to +0.212 | $+196.68 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1643 vs market 0.1665 -> **model is sharper**

## 2:00 left (3100 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2858 | 60.8% | 59.3% | +0.015 | +0.001 to +0.028 | $+419.66 | PASSES |
| Lean (bet the side BTC is on now) | 2802 | 82.0% | 80.3% | +0.017 | +0.004 to +0.031 | $+487.78 | PASSES |
| Edge (model beats the ask by 3c+) | 2336 | 20.8% | 19.4% | +0.014 | +0.001 to +0.028 | $+336.44 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 81 | 88.9% | 72.6% | +0.163 | +0.093 to +0.232 | $+131.75 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1284 vs market 0.1281 -> **market is sharper**

## 1:00 left (3055 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2231 | 49.1% | 45.8% | +0.033 | +0.020 to +0.046 | $+732.07 | PASSES |
| Lean (bet the side BTC is on now) | 1826 | 86.5% | 81.5% | +0.050 | +0.035 to +0.066 | $+915.68 | PASSES |
| Edge (model beats the ask by 3c+) | 2691 | 14.6% | 11.7% | +0.030 | +0.020 to +0.039 | $+795.44 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0824 vs market 0.0893 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3194, bias $-0.01, sd $0.29 (set BASIS_SD near 0)
- spot at open: n=3193, bias $-4.73, sd $38.42 (set BASIS_SD near 38)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3717 | 1882 | 55% | 57% |
| 60%-70% | 3341 | 2022 | 65% | 71% |
| 70%-80% | 2758 | 1833 | 75% | 82% |
| 80%-90% | 5427 | 2410 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3177 | 15074 | 0.1548 | 0.1586 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3225 (3177 with decision logging, v16+)
- Markets with a signal: 1057
- Alerts attempted: 487 · delivered: 480 · delivery failed: 7
- Simulated fills (quote available, size not verified): 125
- Expired alerts: 355 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 415 markets, would have won 281, +344.78 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 211 markets, would have won 167, +568.27 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 19 markets, would have won 13, +14.66 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 440/480 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3294 · valid comparisons: 3039
- Missing/untrusted: 63 sampling gaps (>6s hole or <20 samples), 160 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-4.23, typical gap $8.57, worst $359.05
- Coinbase would have named the wrong winner: 87/3039 (2.9%)
- Rounds settling within $10 of the target: 323, wrong winner 81 (25%)
- Rounds settling within $25 of the target: 809, wrong winner 87 (11%)
- Rounds settling within $50 of the target: 1414, wrong winner 87 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 479 (goal: 300)
- Simulated paper trades: 125 · no-trade (expired/unconfirmed): 354
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 52/125 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -170.51 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 487
- Coinbase trade -> we received it: median 990 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1577 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 217/479 | 262 | 0 | +175.56 |
| 10s | 204/479 | 275 | 0 | +138.77 |
| 20s | 173/479 | 306 | 0 | -14.01 |
| 30s | 125/479 | 354 | 0 | -170.51 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 300 · loops: 494927 · loops over 5s: 23 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

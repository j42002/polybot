# polybot report

Updated 2026-12-13 03:05 UTC | 23356 checkpoints logged | 22138 graded | 4745 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4697 settled rounds observed · 700 alerts (689 delivered) · **181 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 110/4493 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 418
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1587 on 4697 rounds -> model sharper
3. **Simulated profit after fees:** -93.02 on 181 trades of $10 · win rate 45% vs break-even 45%, 95% range per trade -2.24 to +1.21
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 181 trades at the live 0.11 coefficient -108.52 · zero fee +5.01. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 320/689 · 10s 296/689 · 20s 253/689 · 30s 181/689
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 447 runs, stalls over 5s 41/737436 loops, longest BTC price gap 21.8s · checks with no market quote 1105/23084 (book fallback used 8596) · bad close samples 93 · undelivered alerts 11 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 181/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 181/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 424/688 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 181 tickets at every delay (right 81/181): 5s -146.72 · 10s -152.85 · 20s -146.38 · 30s -93.02. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 139, of which right 95/139. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4183 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4143 | 65.7% | 65.5% | +0.002 | -0.012 to +0.016 | $+94.59 | NO EDGE |
| Lean (bet the side BTC is on now) | 4146 | 67.7% | 67.7% | +0.000 | -0.014 to +0.014 | $+0.97 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2094 | 45.3% | 38.1% | +0.071 | +0.052 to +0.090 | $+1491.89 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 822 | 63.5% | 50.5% | +0.130 | +0.097 to +0.162 | $+1066.44 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2048 vs market 0.2118 -> **model is sharper**

## 3:30 left (4438 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4386 | 66.3% | 64.3% | +0.020 | +0.007 to +0.033 | $+879.12 | PASSES |
| Lean (bet the side BTC is on now) | 4392 | 72.4% | 71.7% | +0.007 | -0.006 to +0.019 | $+293.15 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2536 | 38.3% | 33.0% | +0.053 | +0.036 to +0.069 | $+1334.73 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 499 | 63.1% | 51.6% | +0.116 | +0.075 to +0.157 | $+576.97 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1887 -> **model is sharper**

## 3:00 left (4487 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4412 | 66.5% | 63.5% | +0.030 | +0.018 to +0.042 | $+1336.31 | PASSES |
| Lean (bet the side BTC is on now) | 4418 | 75.7% | 75.2% | +0.005 | -0.008 to +0.017 | $+202.75 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2831 | 32.6% | 28.3% | +0.044 | +0.029 to +0.058 | $+1239.81 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 170 | 85.9% | 72.1% | +0.138 | +0.085 to +0.191 | $+234.39 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1656 vs market 0.1688 -> **model is sharper**

## 2:00 left (4535 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4209 | 61.8% | 59.5% | +0.023 | +0.012 to +0.034 | $+972.59 | PASSES |
| Lean (bet the side BTC is on now) | 4135 | 82.6% | 80.1% | +0.024 | +0.013 to +0.035 | $+1011.38 | PASSES |
| Edge (model beats the ask by 3c+) | 3386 | 21.2% | 19.5% | +0.017 | +0.006 to +0.028 | $+581.81 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 115 | 91.3% | 73.1% | +0.182 | +0.130 to +0.234 | $+209.69 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1270 vs market 0.1269 -> **market is sharper**

## 1:00 left (4495 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3333 | 49.4% | 46.3% | +0.031 | +0.020 to +0.041 | $+1021.08 | PASSES |
| Lean (bet the side BTC is on now) | 2749 | 87.0% | 81.5% | +0.055 | +0.043 to +0.068 | $+1521.99 | PASSES |
| Edge (model beats the ask by 3c+) | 3951 | 14.7% | 11.8% | +0.029 | +0.021 to +0.037 | $+1137.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0807 vs market 0.0880 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4711, bias $-0.01, sd $0.24 (set BASIS_SD near 0)
- spot at open: n=4710, bias $-3.31, sd $34.25 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5439 | 2772 | 55% | 57% |
| 60%-70% | 4938 | 2986 | 65% | 70% |
| 70%-80% | 3965 | 2674 | 75% | 83% |
| 80%-90% | 7785 | 3539 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4697 | 21958 | 0.1544 | 0.1587 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4745 (4697 with decision logging, v16+)
- Markets with a signal: 1460
- Alerts attempted: 700 · delivered: 689 · delivery failed: 11
- Simulated fills (quote available, size not verified): 181
- Expired alerts: 508 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 578 markets, would have won 394, +523.88 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 257 markets, would have won 207, +719.33 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 2 markets, would have won 1, -1.25 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 27 markets, would have won 19, +24.73 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 640/689 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4911 · valid comparisons: 4493
- Missing/untrusted: 93 sampling gaps (>6s hole or <20 samples), 287 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.33, typical gap $7.82, worst $359.05
- Coinbase would have named the wrong winner: 110/4493 (2.4%)
- Rounds settling within $10 of the target: 493, wrong winner 104 (21%)
- Rounds settling within $25 of the target: 1218, wrong winner 110 (9%)
- Rounds settling within $50 of the target: 2148, wrong winner 110 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 688 (goal: 300)
- Simulated paper trades: 181 · no-trade (expired/unconfirmed): 507
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 81/181 = 45% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -93.02 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 700
- Coinbase trade -> we received it: median 987 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 72 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 320/688 | 368 | 0 | +414.09 |
| 10s | 296/688 | 392 | 0 | +395.82 |
| 20s | 253/688 | 435 | 0 | +155.67 |
| 30s | 181/688 | 507 | 0 | -93.02 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 447 · loops: 737436 · loops over 5s: 41 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

# polybot report

Updated 2026-12-11 16:56 UTC | 21525 checkpoints logged | 20453 graded | 4375 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4327 settled rounds observed · 649 alerts (640 delivered) · **162 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 97/4136 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 379
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1576 on 4327 rounds -> model sharper
3. **Simulated profit after fees:** -164.66 on 162 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.82 to +0.79
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 162 trades at the live 0.11 coefficient -178.59 · zero fee -76.62. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 284/640 · 10s 263/640 · 20s 225/640 · 30s 162/640
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 411 runs, stalls over 5s 37/678047 loops, longest BTC price gap 21.8s · checks with no market quote 958/21253 (book fallback used 7943) · bad close samples 88 · undelivered alerts 9 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 162/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 162/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 392/639 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 162 tickets at every delay (right 69/162): 5s -200.27 · 10s -208.06 · 20s -198.73 · 30s -164.66. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 122, of which right 86/122. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3867 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3827 | 65.9% | 65.4% | +0.005 | -0.010 to +0.019 | $+189.94 | NO EDGE |
| Lean (bet the side BTC is on now) | 3830 | 68.0% | 67.7% | +0.003 | -0.012 to +0.017 | $+110.86 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1947 | 45.1% | 38.1% | +0.070 | +0.050 to +0.089 | $+1354.19 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 768 | 63.4% | 50.6% | +0.128 | +0.095 to +0.162 | $+985.19 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2110 -> **model is sharper**

## 3:30 left (4104 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4052 | 66.4% | 64.3% | +0.021 | +0.008 to +0.035 | $+861.68 | PASSES |
| Lean (bet the side BTC is on now) | 4058 | 72.9% | 71.8% | +0.011 | -0.002 to +0.025 | $+461.54 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2357 | 38.1% | 32.9% | +0.052 | +0.035 to +0.069 | $+1232.16 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 463 | 63.3% | 51.5% | +0.118 | +0.076 to +0.160 | $+546.29 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1828 vs market 0.1874 -> **model is sharper**

## 3:00 left (4150 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4077 | 67.0% | 63.6% | +0.034 | +0.021 to +0.046 | $+1368.09 | PASSES |
| Lean (bet the side BTC is on now) | 4081 | 76.1% | 75.4% | +0.007 | -0.005 to +0.020 | $+301.68 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2624 | 32.1% | 28.1% | +0.040 | +0.025 to +0.055 | $+1051.50 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 157 | 87.3% | 72.4% | +0.149 | +0.096 to +0.202 | $+233.69 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1643 vs market 0.1672 -> **model is sharper**

## 2:00 left (4187 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3869 | 61.8% | 59.5% | +0.023 | +0.012 to +0.035 | $+906.07 | PASSES |
| Lean (bet the side BTC is on now) | 3798 | 82.6% | 80.3% | +0.022 | +0.011 to +0.034 | $+854.23 | PASSES |
| Edge (model beats the ask by 3c+) | 3139 | 20.6% | 19.1% | +0.015 | +0.004 to +0.027 | $+479.97 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 102 | 90.2% | 73.0% | +0.172 | +0.114 to +0.231 | $+175.73 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1264 vs market 0.1259 -> **market is sharper**

## 1:00 left (4145 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3047 | 49.1% | 45.8% | +0.033 | +0.022 to +0.044 | $+1008.34 | PASSES |
| Lean (bet the side BTC is on now) | 2490 | 86.9% | 81.3% | +0.055 | +0.042 to +0.068 | $+1374.58 | PASSES |
| Edge (model beats the ask by 3c+) | 3657 | 14.4% | 11.6% | +0.028 | +0.020 to +0.036 | $+1021.64 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0800 vs market 0.0872 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4341, bias $-0.01, sd $0.25 (set BASIS_SD near 0)
- spot at open: n=4340, bias $-3.85, sd $35.42 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5004 | 2545 | 55% | 57% |
| 60%-70% | 4513 | 2738 | 65% | 71% |
| 70%-80% | 3663 | 2460 | 75% | 83% |
| 80%-90% | 7262 | 3270 | 87% | 97% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4327 | 20273 | 0.1536 | 0.1576 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4375 (4327 with decision logging, v16+)
- Markets with a signal: 1358
- Alerts attempted: 649 · delivered: 640 · delivery failed: 9
- Simulated fills (quote available, size not verified): 162
- Expired alerts: 478 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 532 markets, would have won 364, +493.25 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 245 markets, would have won 196, +674.35 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 24 markets, would have won 17, +21.89 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 593/640 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4515 · valid comparisons: 4136
- Missing/untrusted: 88 sampling gaps (>6s hole or <20 samples), 253 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.78, typical gap $7.95, worst $359.05
- Coinbase would have named the wrong winner: 97/4136 (2.3%)
- Rounds settling within $10 of the target: 422, wrong winner 91 (22%)
- Rounds settling within $25 of the target: 1054, wrong winner 97 (9%)
- Rounds settling within $50 of the target: 1886, wrong winner 97 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 639 (goal: 300)
- Simulated paper trades: 162 · no-trade (expired/unconfirmed): 477
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 69/162 = 43% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -164.66 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 649
- Coinbase trade -> we received it: median 979 ms (worst 11434)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 284/639 | 355 | 0 | +312.92 |
| 10s | 263/639 | 376 | 0 | +261.70 |
| 20s | 225/639 | 414 | 0 | +68.11 |
| 30s | 162/639 | 477 | 0 | -164.66 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 411 · loops: 678047 · loops over 5s: 37 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

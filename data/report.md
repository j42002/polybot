# polybot report

Updated 2026-12-16 01:18 UTC | 27118 checkpoints logged | 25809 graded | 5515 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5467 settled rounds observed · 769 alerts (754 delivered) · **196 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 120/5223 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 502
2. **Model vs market accuracy (Brier, lower is better):** model 0.1545 vs market 0.1583 on 5467 rounds -> model sharper
3. **Simulated profit after fees:** -125.73 on 196 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.29 to +1.00
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 196 trades at the live 0.11 coefficient -142.55 · zero fee -19.27. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 368/754 · 10s 336/754 · 20s 287/754 · 30s 196/754
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 521 runs, stalls over 5s 52/859505 loops, longest BTC price gap 21.8s · checks with no market quote 1198/26846 (book fallback used 10161) · bad close samples 110 · undelivered alerts 15 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 196/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 196/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 465/753 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 196 tickets at every delay (right 87/196): 5s -181.91 · 10s -188.10 · 20s -181.69 · 30s -125.73. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 172, of which right 121/172. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4911 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4871 | 66.1% | 65.6% | +0.005 | -0.008 to +0.018 | $+236.52 | NO EDGE |
| Lean (bet the side BTC is on now) | 4874 | 67.9% | 67.9% | +0.000 | -0.013 to +0.013 | $+16.40 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2416 | 44.7% | 38.0% | +0.067 | +0.050 to +0.085 | $+1629.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 928 | 64.0% | 50.6% | +0.134 | +0.104 to +0.164 | $+1243.00 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2100 -> **model is sharper**

## 3:30 left (5176 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5124 | 66.5% | 64.6% | +0.018 | +0.007 to +0.030 | $+944.13 | PASSES |
| Lean (bet the side BTC is on now) | 5130 | 72.7% | 72.0% | +0.007 | -0.005 to +0.019 | $+368.88 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2942 | 37.0% | 32.5% | +0.045 | +0.030 to +0.061 | $+1338.36 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 557 | 62.8% | 51.4% | +0.115 | +0.076 to +0.154 | $+638.51 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1838 vs market 0.1875 -> **model is sharper**

## 3:00 left (5229 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5151 | 66.3% | 63.5% | +0.028 | +0.017 to +0.039 | $+1423.41 | PASSES |
| Lean (bet the side BTC is on now) | 5158 | 75.8% | 75.3% | +0.005 | -0.006 to +0.016 | $+246.26 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3296 | 32.0% | 27.9% | +0.041 | +0.027 to +0.054 | $+1343.67 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 187 | 84.0% | 72.2% | +0.118 | +0.065 to +0.171 | $+220.53 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1655 vs market 0.1685 -> **model is sharper**

## 2:00 left (5269 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4910 | 61.8% | 59.7% | +0.021 | +0.011 to +0.031 | $+1026.72 | PASSES |
| Lean (bet the side BTC is on now) | 4829 | 82.5% | 80.3% | +0.022 | +0.012 to +0.032 | $+1065.37 | PASSES |
| Edge (model beats the ask by 3c+) | 3930 | 21.0% | 19.3% | +0.017 | +0.007 to +0.027 | $+668.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 137 | 92.0% | 73.1% | +0.189 | +0.142 to +0.235 | $+258.69 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1277 vs market 0.1274 -> **market is sharper**

## 1:00 left (5224 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3880 | 49.4% | 46.4% | +0.030 | +0.020 to +0.039 | $+1151.28 | PASSES |
| Lean (bet the side BTC is on now) | 3212 | 86.8% | 81.8% | +0.049 | +0.038 to +0.061 | $+1585.36 | PASSES |
| Edge (model beats the ask by 3c+) | 4604 | 14.7% | 11.7% | +0.030 | +0.023 to +0.037 | $+1381.16 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0812 vs market 0.0883 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5481, bias $-0.01, sd $0.22 (set BASIS_SD near 0)
- spot at open: n=5480, bias $-2.77, sd $32.76 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6322 | 3217 | 55% | 57% |
| 60%-70% | 5803 | 3488 | 65% | 70% |
| 70%-80% | 4619 | 3117 | 75% | 83% |
| 80%-90% | 9054 | 4117 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5467 | 25629 | 0.1545 | 0.1583 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5515 (5467 with decision logging, v16+)
- Markets with a signal: 1649
- Alerts attempted: 769 · delivered: 754 · delivery failed: 15
- Simulated fills (quote available, size not verified): 196
- Expired alerts: 558 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 670 markets, would have won 455, +604.69 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 290 markets, would have won 234, +807.55 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 703/754 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5725 · valid comparisons: 5223
- Missing/untrusted: 110 sampling gaps (>6s hole or <20 samples), 354 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.79, typical gap $7.47, worst $359.05
- Coinbase would have named the wrong winner: 120/5223 (2.3%)
- Rounds settling within $10 of the target: 584, wrong winner 114 (20%)
- Rounds settling within $25 of the target: 1433, wrong winner 120 (8%)
- Rounds settling within $50 of the target: 2545, wrong winner 120 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 753 (goal: 300)
- Simulated paper trades: 196 · no-trade (expired/unconfirmed): 557
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 87/196 = 44% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -125.73 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 769
- Coinbase trade -> we received it: median 988 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 368/753 | 385 | 0 | +593.88 |
| 10s | 336/753 | 417 | 0 | +527.03 |
| 20s | 287/753 | 466 | 0 | +260.65 |
| 30s | 196/753 | 557 | 0 | -125.73 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 521 · loops: 859505 · loops over 5s: 52 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

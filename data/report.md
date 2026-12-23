# polybot report

Updated 2026-12-23 17:17 UTC | 36926 checkpoints logged | 33673 graded | 7502 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7454 settled rounds observed · 993 alerts (974 delivered) · **254 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 149/7118 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 727
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1572 on 7454 rounds -> model sharper
3. **Simulated profit after fees:** -300.44 on 254 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.64 to +0.28
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 254 trades at the live 0.11 coefficient -322.23 · zero fee -162.64. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 487/974 · 10s 424/974 · 20s 351/974 · 30s 254/974
5. **Max drawdown:** -374.55
6. **Loop health and missing data:** 714 runs, stalls over 5s 68/1177909 loops, longest BTC price gap 1162.7s · checks with no market quote 3138/36654 (book fallback used 12522) · bad close samples 163 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 254/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 254/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 595/972 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 254 tickets at every delay (right 105/254): 5s -400.49 · 10s -406.89 · 20s -388.39 · 30s -300.44. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 233, of which right 158/233. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6151 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6105 | 66.0% | 65.4% | +0.006 | -0.005 to +0.018 | $+369.80 | NO EDGE |
| Lean (bet the side BTC is on now) | 6114 | 67.9% | 67.6% | +0.003 | -0.008 to +0.015 | $+200.09 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3015 | 45.1% | 38.4% | +0.066 | +0.051 to +0.082 | $+2004.57 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1189 | 63.7% | 50.7% | +0.130 | +0.103 to +0.156 | $+1540.66 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2035 vs market 0.2096 -> **model is sharper**

## 3:30 left (6524 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6463 | 65.9% | 64.3% | +0.016 | +0.005 to +0.026 | $+1007.74 | PASSES |
| Lean (bet the side BTC is on now) | 6476 | 72.6% | 71.8% | +0.008 | -0.003 to +0.018 | $+499.08 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3688 | 37.8% | 33.0% | +0.048 | +0.035 to +0.062 | $+1775.67 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 712 | 62.9% | 50.9% | +0.120 | +0.085 to +0.154 | $+854.08 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1840 vs market 0.1883 -> **model is sharper**

## 3:00 left (6675 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6584 | 66.2% | 63.6% | +0.026 | +0.016 to +0.036 | $+1719.59 | PASSES |
| Lean (bet the side BTC is on now) | 6600 | 75.8% | 75.1% | +0.007 | -0.003 to +0.017 | $+440.06 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4147 | 32.1% | 28.3% | +0.038 | +0.026 to +0.050 | $+1576.52 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 242 | 85.1% | 72.3% | +0.129 | +0.083 to +0.174 | $+311.38 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1657 vs market 0.1679 -> **model is sharper**

## 2:00 left (7199 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6744 | 62.0% | 59.4% | +0.026 | +0.017 to +0.034 | $+1735.53 | PASSES |
| Lean (bet the side BTC is on now) | 6652 | 82.2% | 79.9% | +0.023 | +0.015 to +0.032 | $+1551.71 | PASSES |
| Edge (model beats the ask by 3c+) | 5373 | 22.0% | 19.9% | +0.020 | +0.011 to +0.029 | $+1084.96 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 207 | 91.3% | 72.5% | +0.188 | +0.149 to +0.228 | $+389.91 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1288 vs market 0.1293 -> **model is sharper**

## 1:00 left (7124 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5359 | 49.9% | 46.8% | +0.031 | +0.023 to +0.039 | $+1649.34 | PASSES |
| Lean (bet the side BTC is on now) | 4482 | 86.7% | 81.6% | +0.051 | +0.041 to +0.061 | $+2279.05 | PASSES |
| Edge (model beats the ask by 3c+) | 6259 | 14.9% | 12.0% | +0.029 | +0.023 to +0.036 | $+1833.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0829 vs market 0.0892 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7468, bias $-0.00, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7466, bias $-1.48, sd $34.15 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8196 | 4201 | 55% | 57% |
| 60%-70% | 7477 | 4578 | 65% | 71% |
| 70%-80% | 5985 | 4094 | 75% | 83% |
| 80%-90% | 12004 | 5546 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7454 | 33493 | 0.1535 | 0.1572 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7502 (7454 with decision logging, v16+)
- Markets with a signal: 2151
- Alerts attempted: 993 · delivered: 974 · delivery failed: 19
- Simulated fills (quote available, size not verified): 254
- Expired alerts: 720 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 872 markets, would have won 602, +832.62 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 384 markets, would have won 309, +1052.89 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 6 markets, would have won 2, -11.45 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 46 markets, would have won 36, +68.23 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 922/974 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7845 · valid comparisons: 7118
- Missing/untrusted: 163 sampling gaps (>6s hole or <20 samples), 526 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.78, typical gap $16.01, worst $559.71
- Coinbase would have named the wrong winner: 149/7118 (2.1%)
- Rounds settling within $10 of the target: 849, wrong winner 138 (16%)
- Rounds settling within $25 of the target: 2086, wrong winner 145 (7%)
- Rounds settling within $50 of the target: 3648, wrong winner 145 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 973 (goal: 300)
- Simulated paper trades: 254 · no-trade (expired/unconfirmed): 719
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 105/254 = 41% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -300.44 at $10 a trade · max drawdown: -374.55

## Ticket speed (measured, not assumed)

- Tickets: 993
- Coinbase trade -> we received it: median 1000 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 487/973 | 486 | 0 | +489.74 |
| 10s | 424/973 | 549 | 0 | +343.23 |
| 20s | 351/973 | 622 | 0 | +29.42 |
| 30s | 254/973 | 719 | 0 | -300.44 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 714 · loops: 1177909 · loops over 5s: 68 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

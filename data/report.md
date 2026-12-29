# polybot report

Updated 2026-12-29 13:54 UTC | 44435 checkpoints logged | 39487 graded | 9024 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8976 settled rounds observed · 1172 alerts (1140 delivered) · **293 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 177/8570 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 889
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1573 on 8976 rounds -> model sharper
3. **Simulated profit after fees:** -342.44 on 293 trades of $10 · win rate 41% vs break-even 46%, 95% range per trade -2.53 to +0.19
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 293 trades at the live 0.11 coefficient -367.40 · zero fee -184.69. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 584/1140 · 10s 511/1140 · 20s 398/1140 · 30s 293/1140
5. **Max drawdown:** -390.57
6. **Loop health and missing data:** 861 runs, stalls over 5s 91/1420388 loops, longest BTC price gap 1162.7s · checks with no market quote 4839/44163 (book fallback used 14424) · bad close samples 190 · undelivered alerts 32 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 293/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 293/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 697/1139 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 293 tickets at every delay (right 121/293): 5s -439.81 · 10s -446.43 · 20s -430.10 · 30s -342.44. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 291, of which right 198/291. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7052 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7004 | 65.9% | 65.3% | +0.006 | -0.005 to +0.016 | $+401.59 | NO EDGE |
| Lean (bet the side BTC is on now) | 7015 | 67.9% | 67.6% | +0.003 | -0.007 to +0.014 | $+231.35 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3453 | 45.1% | 38.6% | +0.065 | +0.050 to +0.080 | $+2233.67 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1369 | 64.0% | 50.8% | +0.132 | +0.107 to +0.157 | $+1810.20 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2099 -> **model is sharper**

## 3:30 left (7528 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7465 | 65.9% | 64.3% | +0.017 | +0.007 to +0.026 | $+1242.60 | PASSES |
| Lean (bet the side BTC is on now) | 7480 | 72.4% | 71.7% | +0.007 | -0.002 to +0.017 | $+552.22 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4233 | 38.3% | 33.4% | +0.050 | +0.037 to +0.062 | $+2097.56 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 852 | 62.8% | 50.9% | +0.119 | +0.088 to +0.151 | $+1015.91 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1888 -> **model is sharper**

## 3:00 left (7753 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7656 | 66.1% | 63.5% | +0.026 | +0.017 to +0.035 | $+1992.12 | PASSES |
| Lean (bet the side BTC is on now) | 7672 | 75.7% | 74.9% | +0.008 | -0.001 to +0.017 | $+590.41 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4766 | 32.3% | 28.4% | +0.039 | +0.027 to +0.050 | $+1840.03 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 277 | 85.9% | 72.2% | +0.137 | +0.096 to +0.178 | $+380.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1684 -> **model is sharper**

## 2:00 left (8573 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8049 | 61.6% | 59.3% | +0.023 | +0.015 to +0.031 | $+1866.30 | PASSES |
| Lean (bet the side BTC is on now) | 7935 | 81.7% | 79.7% | +0.020 | +0.012 to +0.028 | $+1594.29 | PASSES |
| Edge (model beats the ask by 3c+) | 6383 | 22.5% | 20.1% | +0.024 | +0.016 to +0.032 | $+1543.70 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 253 | 90.1% | 72.1% | +0.180 | +0.143 to +0.217 | $+454.92 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1308 vs market 0.1313 -> **model is sharper**

## 1:00 left (8581 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6504 | 50.4% | 47.2% | +0.032 | +0.024 to +0.039 | $+2076.49 | PASSES |
| Lean (bet the side BTC is on now) | 5453 | 86.6% | 81.6% | +0.050 | +0.041 to +0.059 | $+2732.03 | PASSES |
| Edge (model beats the ask by 3c+) | 7558 | 14.7% | 11.9% | +0.027 | +0.021 to +0.033 | $+2055.66 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0840 vs market 0.0898 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8990, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=8988, bias $-1.36, sd $31.86 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9620 | 4952 | 55% | 57% |
| 60%-70% | 8737 | 5371 | 65% | 71% |
| 70%-80% | 6997 | 4821 | 75% | 83% |
| 80%-90% | 14122 | 6610 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8976 | 39307 | 0.1536 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9024 (8976 with decision logging, v16+)
- Markets with a signal: 2520
- Alerts attempted: 1172 · delivered: 1140 · delivery failed: 32
- Simulated fills (quote available, size not verified): 293
- Expired alerts: 847 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1009 markets, would have won 702, +1012.73 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 443 markets, would have won 356, +1202.20 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 59 markets, would have won 49, +112.42 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1085/1140 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9459 · valid comparisons: 8570
- Missing/untrusted: 190 sampling gaps (>6s hole or <20 samples), 661 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.63, typical gap $14.65, worst $559.71
- Coinbase would have named the wrong winner: 177/8570 (2.1%)
- Rounds settling within $10 of the target: 1103, wrong winner 166 (15%)
- Rounds settling within $25 of the target: 2653, wrong winner 173 (7%)
- Rounds settling within $50 of the target: 4573, wrong winner 173 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1139 (goal: 300)
- Simulated paper trades: 293 · no-trade (expired/unconfirmed): 846
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 121/293 = 41% vs break-even 45.5% (price paid + fee)
- Paper P&L after fees: -342.44 at $10 a trade · max drawdown: -390.57

## Ticket speed (measured, not assumed)

- Tickets: 1172
- Coinbase trade -> we received it: median 1002 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 584/1139 | 555 | 0 | +669.40 |
| 10s | 511/1139 | 628 | 0 | +476.04 |
| 20s | 398/1139 | 741 | 0 | -1.71 |
| 30s | 293/1139 | 846 | 0 | -342.44 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 861 · loops: 1420388 · loops over 5s: 91 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

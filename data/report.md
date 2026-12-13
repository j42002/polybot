# polybot report

Updated 2026-12-13 16:22 UTC | 24085 checkpoints logged | 22831 graded | 4892 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4844 settled rounds observed · 712 alerts (698 delivered) · **185 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 113/4632 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 433
2. **Model vs market accuracy (Brier, lower is better):** model 0.1546 vs market 0.1586 on 4844 rounds -> model sharper
3. **Simulated profit after fees:** -96.22 on 185 trades of $10 · win rate 45% vs break-even 45%, 95% range per trade -2.22 to +1.18
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 185 trades at the live 0.11 coefficient -112.05 · zero fee +3.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 327/698 · 10s 303/698 · 20s 258/698 · 30s 185/698
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 461 runs, stalls over 5s 47/760519 loops, longest BTC price gap 21.8s · checks with no market quote 1139/23813 (book fallback used 8870) · bad close samples 97 · undelivered alerts 14 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 185/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 185/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 427/697 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 185 tickets at every delay (right 83/185): 5s -152.76 · 10s -158.89 · 20s -152.34 · 30s -96.22. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 142, of which right 95/142. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4317 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4277 | 65.6% | 65.4% | +0.002 | -0.012 to +0.016 | $+77.11 | NO EDGE |
| Lean (bet the side BTC is on now) | 4280 | 67.6% | 67.7% | -0.001 | -0.014 to +0.013 | $-24.68 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2152 | 45.3% | 38.2% | +0.071 | +0.052 to +0.090 | $+1526.04 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 843 | 63.6% | 50.5% | +0.130 | +0.099 to +0.162 | $+1099.52 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2049 vs market 0.2117 -> **model is sharper**

## 3:30 left (4575 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4523 | 66.3% | 64.4% | +0.019 | +0.007 to +0.032 | $+871.69 | PASSES |
| Lean (bet the side BTC is on now) | 4529 | 72.4% | 71.8% | +0.007 | -0.006 to +0.020 | $+314.05 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2609 | 38.3% | 33.1% | +0.052 | +0.036 to +0.068 | $+1364.40 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 508 | 63.0% | 51.6% | +0.114 | +0.073 to +0.154 | $+577.25 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1886 -> **model is sharper**

## 3:00 left (4628 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4552 | 66.4% | 63.5% | +0.029 | +0.017 to +0.041 | $+1318.72 | PASSES |
| Lean (bet the side BTC is on now) | 4558 | 75.6% | 75.1% | +0.004 | -0.008 to +0.016 | $+193.01 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2922 | 32.6% | 28.3% | +0.043 | +0.029 to +0.058 | $+1263.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 174 | 85.1% | 72.0% | +0.131 | +0.077 to +0.184 | $+227.63 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1692 -> **model is sharper**

## 2:00 left (4676 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4345 | 61.7% | 59.4% | +0.023 | +0.012 to +0.034 | $+1000.81 | PASSES |
| Lean (bet the side BTC is on now) | 4269 | 82.6% | 80.1% | +0.025 | +0.014 to +0.036 | $+1054.49 | PASSES |
| Edge (model beats the ask by 3c+) | 3496 | 21.2% | 19.6% | +0.017 | +0.006 to +0.027 | $+578.36 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 123 | 91.9% | 73.1% | +0.188 | +0.139 to +0.237 | $+231.36 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1272 vs market 0.1269 -> **market is sharper**

## 1:00 left (4635 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3441 | 49.5% | 46.5% | +0.031 | +0.020 to +0.041 | $+1052.19 | PASSES |
| Lean (bet the side BTC is on now) | 2842 | 87.0% | 81.6% | +0.054 | +0.042 to +0.066 | $+1536.40 | PASSES |
| Edge (model beats the ask by 3c+) | 4077 | 14.6% | 11.8% | +0.028 | +0.020 to +0.036 | $+1133.74 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0808 vs market 0.0875 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4858, bias $-0.01, sd $0.24 (set BASIS_SD near 0)
- spot at open: n=4857, bias $-3.15, sd $33.85 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5621 | 2864 | 55% | 57% |
| 60%-70% | 5095 | 3083 | 65% | 70% |
| 70%-80% | 4087 | 2753 | 75% | 83% |
| 80%-90% | 8017 | 3654 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4844 | 22651 | 0.1546 | 0.1586 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4892 (4844 with decision logging, v16+)
- Markets with a signal: 1496
- Alerts attempted: 712 · delivered: 698 · delivery failed: 14
- Simulated fills (quote available, size not verified): 185
- Expired alerts: 513 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 594 markets, would have won 406, +546.11 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 267 markets, would have won 215, +743.61 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 28 markets, would have won 20, +27.53 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 649/698 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5065 · valid comparisons: 4632
- Missing/untrusted: 97 sampling gaps (>6s hole or <20 samples), 298 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.15, typical gap $7.78, worst $359.05
- Coinbase would have named the wrong winner: 113/4632 (2.4%)
- Rounds settling within $10 of the target: 514, wrong winner 107 (21%)
- Rounds settling within $25 of the target: 1275, wrong winner 113 (9%)
- Rounds settling within $50 of the target: 2253, wrong winner 113 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 697 (goal: 300)
- Simulated paper trades: 185 · no-trade (expired/unconfirmed): 512
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 83/185 = 45% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -96.22 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 712
- Coinbase trade -> we received it: median 987 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 72 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 327/697 | 370 | 0 | +376.81 |
| 10s | 303/697 | 394 | 0 | +358.54 |
| 20s | 258/697 | 439 | 0 | +139.31 |
| 30s | 185/697 | 512 | 0 | -96.22 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 461 · loops: 760519 · loops over 5s: 47 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

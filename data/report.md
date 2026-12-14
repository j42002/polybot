# polybot report

Updated 2026-12-14 14:11 UTC | 25287 checkpoints logged | 23981 graded | 5138 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5090 settled rounds observed · 739 alerts (725 delivered) · **192 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 119/4867 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 451
2. **Model vs market accuracy (Brier, lower is better):** model 0.1545 vs market 0.1585 on 5090 rounds -> model sharper
3. **Simulated profit after fees:** -126.18 on 192 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.32 to +1.01
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 192 trades at the live 0.11 coefficient -142.66 · zero fee -21.90. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 348/725 · 10s 320/725 · 20s 274/725 · 30s 192/725
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 484 runs, stalls over 5s 47/798469 loops, longest BTC price gap 21.8s · checks with no market quote 1192/25015 (book fallback used 9341) · bad close samples 101 · undelivered alerts 14 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 192/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 192/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 442/724 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 192 tickets at every delay (right 85/192): 5s -182.37 · 10s -188.52 · 20s -182.11 · 30s -126.18. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 156, of which right 106/156. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4543 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4503 | 65.9% | 65.5% | +0.004 | -0.010 to +0.017 | $+166.09 | NO EDGE |
| Lean (bet the side BTC is on now) | 4506 | 67.8% | 67.7% | +0.001 | -0.013 to +0.014 | $+34.37 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2253 | 45.0% | 38.2% | +0.068 | +0.050 to +0.087 | $+1540.87 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 873 | 63.5% | 50.6% | +0.129 | +0.097 to +0.160 | $+1123.15 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2105 -> **model is sharper**

## 3:30 left (4805 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4753 | 66.3% | 64.4% | +0.019 | +0.007 to +0.031 | $+911.14 | PASSES |
| Lean (bet the side BTC is on now) | 4759 | 72.5% | 71.8% | +0.007 | -0.006 to +0.019 | $+318.68 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2735 | 37.9% | 32.9% | +0.050 | +0.034 to +0.066 | $+1364.09 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 535 | 62.8% | 51.4% | +0.114 | +0.074 to +0.153 | $+607.50 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1840 vs market 0.1884 -> **model is sharper**

## 3:00 left (4859 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4782 | 66.4% | 63.5% | +0.029 | +0.017 to +0.041 | $+1388.02 | PASSES |
| Lean (bet the side BTC is on now) | 4789 | 75.7% | 75.2% | +0.005 | -0.007 to +0.016 | $+224.98 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3059 | 32.5% | 28.2% | +0.042 | +0.028 to +0.056 | $+1293.58 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 181 | 84.0% | 72.2% | +0.118 | +0.064 to +0.172 | $+213.33 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1657 vs market 0.1689 -> **model is sharper**

## 2:00 left (4907 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4568 | 61.6% | 59.3% | +0.022 | +0.012 to +0.033 | $+1021.31 | PASSES |
| Lean (bet the side BTC is on now) | 4492 | 82.7% | 80.2% | +0.025 | +0.014 to +0.035 | $+1105.49 | PASSES |
| Edge (model beats the ask by 3c+) | 3666 | 21.1% | 19.5% | +0.016 | +0.005 to +0.027 | $+586.63 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 127 | 92.1% | 73.1% | +0.190 | +0.143 to +0.238 | $+241.52 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1274 vs market 0.1268 -> **market is sharper**

## 1:00 left (4867 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3621 | 49.5% | 46.6% | +0.030 | +0.020 to +0.040 | $+1080.12 | PASSES |
| Lean (bet the side BTC is on now) | 2996 | 86.9% | 81.7% | +0.053 | +0.041 to +0.065 | $+1583.98 | PASSES |
| Edge (model beats the ask by 3c+) | 4283 | 14.6% | 11.7% | +0.029 | +0.021 to +0.037 | $+1240.77 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0813 vs market 0.0883 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5104, bias $-0.01, sd $0.23 (set BASIS_SD near 0)
- spot at open: n=5103, bias $-2.97, sd $33.18 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5885 | 2999 | 55% | 57% |
| 60%-70% | 5386 | 3246 | 65% | 70% |
| 70%-80% | 4290 | 2889 | 75% | 83% |
| 80%-90% | 8409 | 3828 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5090 | 23801 | 0.1545 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5138 (5090 with decision logging, v16+)
- Markets with a signal: 1562
- Alerts attempted: 739 · delivered: 725 · delivery failed: 14
- Simulated fills (quote available, size not verified): 192
- Expired alerts: 533 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 626 markets, would have won 426, +558.66 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 275 markets, would have won 221, +760.92 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 29 markets, would have won 21, +31.10 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 674/725 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5318 · valid comparisons: 4867
- Missing/untrusted: 101 sampling gaps (>6s hole or <20 samples), 312 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.96, typical gap $7.66, worst $359.05
- Coinbase would have named the wrong winner: 119/4867 (2.4%)
- Rounds settling within $10 of the target: 552, wrong winner 113 (20%)
- Rounds settling within $25 of the target: 1359, wrong winner 119 (9%)
- Rounds settling within $50 of the target: 2398, wrong winner 119 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 724 (goal: 300)
- Simulated paper trades: 192 · no-trade (expired/unconfirmed): 532
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 85/192 = 44% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -126.18 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 739
- Coinbase trade -> we received it: median 992 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 348/724 | 376 | 0 | +427.85 |
| 10s | 320/724 | 404 | 0 | +395.63 |
| 20s | 274/724 | 450 | 0 | +164.56 |
| 30s | 192/724 | 532 | 0 | -126.18 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 484 · loops: 798469 · loops over 5s: 47 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

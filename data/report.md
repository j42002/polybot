# polybot report

Updated 2026-12-14 06:36 UTC | 24869 checkpoints logged | 23575 graded | 5052 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5004 settled rounds observed · 733 alerts (719 delivered) · **192 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 116/4786 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 444
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1583 on 5004 rounds -> model sharper
3. **Simulated profit after fees:** -126.18 on 192 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.32 to +1.01
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 192 trades at the live 0.11 coefficient -142.66 · zero fee -21.90. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 344/719 · 10s 317/719 · 20s 271/719 · 30s 192/719
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 476 runs, stalls over 5s 47/785269 loops, longest BTC price gap 21.8s · checks with no market quote 1180/24597 (book fallback used 9156) · bad close samples 100 · undelivered alerts 14 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 192/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 192/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 438/718 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 192 tickets at every delay (right 85/192): 5s -182.37 · 10s -188.52 · 20s -182.11 · 30s -126.18. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 152, of which right 103/152. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4462 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4422 | 65.9% | 65.4% | +0.004 | -0.009 to +0.018 | $+195.59 | NO EDGE |
| Lean (bet the side BTC is on now) | 4425 | 67.8% | 67.7% | +0.002 | -0.012 to +0.015 | $+68.65 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2221 | 45.0% | 38.2% | +0.068 | +0.050 to +0.087 | $+1511.01 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 865 | 63.4% | 50.6% | +0.128 | +0.096 to +0.159 | $+1102.89 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2044 vs market 0.2109 -> **model is sharper**

## 3:30 left (4723 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4671 | 66.3% | 64.3% | +0.020 | +0.007 to +0.032 | $+916.60 | PASSES |
| Lean (bet the side BTC is on now) | 4677 | 72.6% | 71.8% | +0.009 | -0.004 to +0.021 | $+403.25 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2692 | 38.0% | 33.0% | +0.051 | +0.035 to +0.067 | $+1362.60 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 528 | 62.9% | 51.5% | +0.114 | +0.074 to +0.154 | $+601.46 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1838 vs market 0.1882 -> **model is sharper**

## 3:00 left (4778 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4701 | 66.3% | 63.4% | +0.029 | +0.018 to +0.041 | $+1376.92 | PASSES |
| Lean (bet the side BTC is on now) | 4708 | 75.7% | 75.1% | +0.006 | -0.006 to +0.018 | $+273.95 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3014 | 32.5% | 28.3% | +0.043 | +0.029 to +0.057 | $+1287.46 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 179 | 84.4% | 72.1% | +0.122 | +0.069 to +0.176 | $+219.26 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1656 vs market 0.1688 -> **model is sharper**

## 2:00 left (4826 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4492 | 61.6% | 59.4% | +0.022 | +0.012 to +0.032 | $+986.50 | PASSES |
| Lean (bet the side BTC is on now) | 4416 | 82.7% | 80.2% | +0.025 | +0.015 to +0.036 | $+1124.18 | PASSES |
| Edge (model beats the ask by 3c+) | 3602 | 21.1% | 19.5% | +0.016 | +0.005 to +0.026 | $+558.59 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 126 | 92.1% | 73.0% | +0.190 | +0.142 to +0.238 | $+239.76 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1272 vs market 0.1265 -> **market is sharper**

## 1:00 left (4786 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3558 | 49.6% | 46.6% | +0.030 | +0.020 to +0.040 | $+1060.51 | PASSES |
| Lean (bet the side BTC is on now) | 2945 | 86.9% | 81.6% | +0.053 | +0.041 to +0.065 | $+1554.41 | PASSES |
| Edge (model beats the ask by 3c+) | 4209 | 14.6% | 11.7% | +0.029 | +0.021 to +0.036 | $+1200.81 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0814 vs market 0.0883 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5018, bias $-0.01, sd $0.23 (set BASIS_SD near 0)
- spot at open: n=5017, bias $-3.05, sd $33.41 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5807 | 2955 | 55% | 57% |
| 60%-70% | 5274 | 3188 | 65% | 71% |
| 70%-80% | 4225 | 2843 | 75% | 83% |
| 80%-90% | 8258 | 3763 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5004 | 23395 | 0.1544 | 0.1583 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5052 (5004 with decision logging, v16+)
- Markets with a signal: 1544
- Alerts attempted: 733 · delivered: 719 · delivery failed: 14
- Simulated fills (quote available, size not verified): 192
- Expired alerts: 527 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 614 markets, would have won 418, +545.48 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 275 markets, would have won 221, +760.92 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 29 markets, would have won 21, +31.10 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 668/719 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5230 · valid comparisons: 4786
- Missing/untrusted: 100 sampling gaps (>6s hole or <20 samples), 306 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.04, typical gap $7.70, worst $359.05
- Coinbase would have named the wrong winner: 116/4786 (2.4%)
- Rounds settling within $10 of the target: 537, wrong winner 110 (20%)
- Rounds settling within $25 of the target: 1335, wrong winner 116 (9%)
- Rounds settling within $50 of the target: 2353, wrong winner 116 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 718 (goal: 300)
- Simulated paper trades: 192 · no-trade (expired/unconfirmed): 526
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 85/192 = 44% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -126.18 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 733
- Coinbase trade -> we received it: median 990 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 344/718 | 374 | 0 | +411.38 |
| 10s | 317/718 | 401 | 0 | +383.99 |
| 20s | 271/718 | 447 | 0 | +152.92 |
| 30s | 192/718 | 526 | 0 | -126.18 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 476 · loops: 785269 · loops over 5s: 47 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

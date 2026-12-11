# polybot report

Updated 2026-12-11 11:15 UTC | 21213 checkpoints logged | 20224 graded | 4312 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4264 settled rounds observed · 642 alerts (633 delivered) · **162 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 96/4077 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 372
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1575 on 4264 rounds -> model sharper
3. **Simulated profit after fees:** -164.66 on 162 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.82 to +0.79
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 162 trades at the live 0.11 coefficient -178.59 · zero fee -76.62. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 283/633 · 10s 262/633 · 20s 224/633 · 30s 162/633
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 405 runs, stalls over 5s 37/668148 loops, longest BTC price gap 21.8s · checks with no market quote 871/20941 (book fallback used 7854) · bad close samples 86 · undelivered alerts 9 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 162/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 162/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 388/632 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 162 tickets at every delay (right 69/162): 5s -200.27 · 10s -208.06 · 20s -198.73 · 30s -164.66. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 121, of which right 85/121. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3837 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3799 | 66.0% | 65.4% | +0.006 | -0.009 to +0.021 | $+229.61 | NO EDGE |
| Lean (bet the side BTC is on now) | 3802 | 68.1% | 67.7% | +0.004 | -0.010 to +0.019 | $+157.93 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1934 | 45.1% | 38.1% | +0.070 | +0.050 to +0.090 | $+1346.85 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 766 | 63.4% | 50.6% | +0.129 | +0.095 to +0.162 | $+986.26 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2109 -> **model is sharper**

## 3:30 left (4065 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4015 | 66.5% | 64.3% | +0.022 | +0.009 to +0.035 | $+882.43 | PASSES |
| Lean (bet the side BTC is on now) | 4021 | 72.9% | 71.8% | +0.012 | -0.002 to +0.025 | $+474.74 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2336 | 38.0% | 32.9% | +0.051 | +0.034 to +0.068 | $+1193.95 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 456 | 63.4% | 51.5% | +0.119 | +0.076 to +0.162 | $+543.48 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1824 vs market 0.1869 -> **model is sharper**

## 3:00 left (4105 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4036 | 67.0% | 63.6% | +0.034 | +0.021 to +0.046 | $+1365.44 | PASSES |
| Lean (bet the side BTC is on now) | 4040 | 76.2% | 75.3% | +0.008 | -0.004 to +0.021 | $+335.87 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2599 | 32.0% | 28.1% | +0.038 | +0.023 to +0.053 | $+996.19 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 156 | 87.2% | 72.3% | +0.149 | +0.095 to +0.202 | $+231.93 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1640 vs market 0.1668 -> **model is sharper**

## 2:00 left (4132 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3823 | 61.7% | 59.4% | +0.022 | +0.011 to +0.034 | $+858.09 | PASSES |
| Lean (bet the side BTC is on now) | 3753 | 82.6% | 80.3% | +0.023 | +0.012 to +0.035 | $+870.93 | PASSES |
| Edge (model beats the ask by 3c+) | 3105 | 20.5% | 19.1% | +0.014 | +0.002 to +0.025 | $+424.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 101 | 90.1% | 73.0% | +0.171 | +0.112 to +0.230 | $+172.55 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1264 vs market 0.1256 -> **market is sharper**

## 1:00 left (4085 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3006 | 49.1% | 45.8% | +0.033 | +0.023 to +0.044 | $+1005.38 | PASSES |
| Lean (bet the side BTC is on now) | 2460 | 86.8% | 81.3% | +0.055 | +0.042 to +0.068 | $+1353.93 | PASSES |
| Edge (model beats the ask by 3c+) | 3605 | 14.5% | 11.7% | +0.028 | +0.020 to +0.037 | $+1021.33 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0802 vs market 0.0876 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4281, bias $-0.01, sd $0.25 (set BASIS_SD near 0)
- spot at open: n=4280, bias $-3.86, sd $35.50 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4964 | 2520 | 55% | 57% |
| 60%-70% | 4473 | 2712 | 65% | 71% |
| 70%-80% | 3621 | 2432 | 75% | 83% |
| 80%-90% | 7155 | 3216 | 87% | 97% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4264 | 20044 | 0.1535 | 0.1575 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4312 (4264 with decision logging, v16+)
- Markets with a signal: 1348
- Alerts attempted: 642 · delivered: 633 · delivery failed: 9
- Simulated fills (quote available, size not verified): 162
- Expired alerts: 471 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 529 markets, would have won 362, +492.43 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 244 markets, would have won 195, +669.38 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 24 markets, would have won 17, +21.89 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 586/633 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4449 · valid comparisons: 4077
- Missing/untrusted: 86 sampling gaps (>6s hole or <20 samples), 250 not settled yet, 36 without a published settlement price
- Coinbase minus settlement: bias $-2.87, typical gap $7.97, worst $359.05
- Coinbase would have named the wrong winner: 96/4077 (2.4%)
- Rounds settling within $10 of the target: 418, wrong winner 90 (22%)
- Rounds settling within $25 of the target: 1039, wrong winner 96 (9%)
- Rounds settling within $50 of the target: 1862, wrong winner 96 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 632 (goal: 300)
- Simulated paper trades: 162 · no-trade (expired/unconfirmed): 470
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 69/162 = 43% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -164.66 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 642
- Coinbase trade -> we received it: median 975 ms (worst 11434)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 283/632 | 349 | 0 | +305.78 |
| 10s | 262/632 | 370 | 0 | +254.56 |
| 20s | 224/632 | 408 | 0 | +60.97 |
| 30s | 162/632 | 470 | 0 | -164.66 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 405 · loops: 668148 · loops over 5s: 37 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

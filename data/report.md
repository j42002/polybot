# polybot report

Updated 2026-12-09 07:05 UTC | 18452 checkpoints logged | 17768 graded | 3760 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3712 settled rounds observed · 550 alerts (543 delivered) · **145 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 91/3546 valid rounds (2.6%) where Coinbase points at the wrong winner · missing 298
2. **Model vs market accuracy (Brier, lower is better):** model 0.1542 vs market 0.1580 on 3712 rounds -> model sharper
3. **Simulated profit after fees:** -187.83 on 145 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.20 to +0.61
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 145 trades at the live 0.11 coefficient -200.28 · zero fee -109.13. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 253/543 · 10s 235/543 · 20s 199/543 · 30s 145/543
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 350 runs, stalls over 5s 32/577412 loops, longest BTC price gap 21.8s · checks with no market quote 571/18180 (book fallback used 6960) · bad close samples 74 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 145/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 145/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 327/542 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 145 tickets at every delay (right 60/145): 5s -219.49 · 10s -225.95 · 20s -211.89 · 30s -187.83. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 108, of which right 76/108. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3388 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3351 | 66.8% | 65.6% | +0.012 | -0.003 to +0.028 | $+408.69 | NO EDGE |
| Lean (bet the side BTC is on now) | 3354 | 68.0% | 67.7% | +0.003 | -0.012 to +0.019 | $+105.85 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1706 | 44.8% | 38.1% | +0.068 | +0.047 to +0.089 | $+1156.35 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 672 | 63.1% | 50.5% | +0.126 | +0.090 to +0.162 | $+844.42 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2110 -> **model is sharper**

## 3:30 left (3592 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3544 | 66.4% | 64.6% | +0.019 | +0.005 to +0.033 | $+661.13 | PASSES |
| Lean (bet the side BTC is on now) | 3550 | 72.9% | 71.8% | +0.011 | -0.003 to +0.025 | $+384.45 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2066 | 37.2% | 32.8% | +0.044 | +0.026 to +0.062 | $+904.06 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 397 | 62.0% | 51.5% | +0.105 | +0.058 to +0.151 | $+415.33 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1825 vs market 0.1859 -> **model is sharper**

## 3:00 left (3616 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3551 | 66.9% | 64.1% | +0.028 | +0.015 to +0.042 | $+1005.46 | PASSES |
| Lean (bet the side BTC is on now) | 3555 | 75.9% | 75.4% | +0.005 | -0.009 to +0.018 | $+160.10 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2292 | 31.3% | 27.9% | +0.034 | +0.018 to +0.050 | $+774.23 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 141 | 87.2% | 72.2% | +0.150 | +0.094 to +0.206 | $+211.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1645 vs market 0.1667 -> **model is sharper**

## 2:00 left (3612 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3330 | 60.9% | 59.0% | +0.019 | +0.007 to +0.031 | $+638.84 | PASSES |
| Lean (bet the side BTC is on now) | 3265 | 82.1% | 80.2% | +0.019 | +0.006 to +0.031 | $+611.73 | PASSES |
| Edge (model beats the ask by 3c+) | 2726 | 20.8% | 19.2% | +0.016 | +0.003 to +0.028 | $+425.05 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 91 | 90.1% | 72.9% | +0.172 | +0.109 to +0.234 | $+156.16 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1277 vs market 0.1272 -> **market is sharper**

## 1:00 left (3560 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2614 | 49.6% | 46.0% | +0.036 | +0.024 to +0.047 | $+928.64 | PASSES |
| Lean (bet the side BTC is on now) | 2135 | 86.6% | 81.3% | +0.052 | +0.038 to +0.066 | $+1115.05 | PASSES |
| Edge (model beats the ask by 3c+) | 3135 | 14.7% | 11.7% | +0.030 | +0.022 to +0.039 | $+951.88 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0808 vs market 0.0883 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3729, bias $-0.01, sd $0.27 (set BASIS_SD near 0)
- spot at open: n=3728, bias $-4.33, sd $36.69 (set BASIS_SD near 37)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4370 | 2204 | 55% | 57% |
| 60%-70% | 3908 | 2363 | 65% | 71% |
| 70%-80% | 3169 | 2123 | 75% | 82% |
| 80%-90% | 6310 | 2810 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3712 | 17588 | 0.1542 | 0.158 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3760 (3712 with decision logging, v16+)
- Markets with a signal: 1180
- Alerts attempted: 550 · delivered: 543 · delivery failed: 7
- Simulated fills (quote available, size not verified): 145
- Expired alerts: 398 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 470 markets, would have won 319, +410.12 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 222 markets, would have won 177, +603.20 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 21 markets, would have won 14, +11.04 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 502/543 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3844 · valid comparisons: 3546
- Missing/untrusted: 74 sampling gaps (>6s hole or <20 samples), 192 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.63, typical gap $8.17, worst $359.05
- Coinbase would have named the wrong winner: 91/3546 (2.6%)
- Rounds settling within $10 of the target: 363, wrong winner 85 (23%)
- Rounds settling within $25 of the target: 917, wrong winner 91 (10%)
- Rounds settling within $50 of the target: 1627, wrong winner 91 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 542 (goal: 300)
- Simulated paper trades: 145 · no-trade (expired/unconfirmed): 397
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 60/145 = 41% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -187.83 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 550
- Coinbase trade -> we received it: median 994 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1582 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 253/542 | 289 | 0 | +237.56 |
| 10s | 235/542 | 307 | 0 | +184.79 |
| 20s | 199/542 | 343 | 0 | +17.01 |
| 30s | 145/542 | 397 | 0 | -187.83 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 350 · loops: 577412 · loops over 5s: 32 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

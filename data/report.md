# polybot report

Updated 2026-12-20 00:17 UTC | 32120 checkpoints logged | 29731 graded | 6530 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6482 settled rounds observed · 862 alerts (846 delivered) · **225 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 138/6190 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 632
2. **Model vs market accuracy (Brier, lower is better):** model 0.1537 vs market 0.1573 on 6482 rounds -> model sharper
3. **Simulated profit after fees:** -192.85 on 225 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.42 to +0.71
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 225 trades at the live 0.11 coefficient -212.26 · zero fee -69.94. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 423/846 · 10s 381/846 · 20s 320/846 · 30s 225/846
5. **Max drawdown:** -263.51
6. **Loop health and missing data:** 621 runs, stalls over 5s 60/1024487 loops, longest BTC price gap 1162.7s · checks with no market quote 2278/31848 (book fallback used 11176) · bad close samples 143 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 225/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 225/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 519/845 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 225 tickets at every delay (right 96/225): 5s -279.30 · 10s -284.88 · 20s -278.49 · 30s -192.85. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 198, of which right 137/198. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5512 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5467 | 66.0% | 65.6% | +0.003 | -0.009 to +0.016 | $+190.81 | NO EDGE |
| Lean (bet the side BTC is on now) | 5475 | 68.0% | 67.8% | +0.002 | -0.010 to +0.014 | $+96.30 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2695 | 44.1% | 37.9% | +0.062 | +0.045 to +0.079 | $+1665.67 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1036 | 63.5% | 50.6% | +0.129 | +0.101 to +0.158 | $+1341.50 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2034 vs market 0.2089 -> **model is sharper**

## 3:30 left (5834 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5775 | 65.8% | 64.6% | +0.013 | +0.001 to +0.024 | $+727.64 | PASSES |
| Lean (bet the side BTC is on now) | 5787 | 72.8% | 72.0% | +0.008 | -0.004 to +0.019 | $+441.97 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3308 | 37.2% | 32.6% | +0.046 | +0.031 to +0.060 | $+1510.89 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 628 | 63.4% | 51.0% | +0.124 | +0.087 to +0.160 | $+776.01 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1878 -> **model is sharper**

## 3:00 left (5934 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5847 | 66.2% | 63.7% | +0.024 | +0.014 to +0.035 | $+1427.00 | PASSES |
| Lean (bet the side BTC is on now) | 5861 | 75.9% | 75.4% | +0.005 | -0.006 to +0.015 | $+274.51 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3726 | 31.7% | 27.9% | +0.038 | +0.025 to +0.051 | $+1415.89 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 216 | 84.3% | 72.2% | +0.120 | +0.071 to +0.169 | $+260.07 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1656 vs market 0.1682 -> **model is sharper**

## 2:00 left (6258 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5837 | 61.8% | 59.4% | +0.024 | +0.015 to +0.033 | $+1398.77 | PASSES |
| Lean (bet the side BTC is on now) | 5757 | 82.3% | 80.1% | +0.022 | +0.012 to +0.031 | $+1253.92 | PASSES |
| Edge (model beats the ask by 3c+) | 4691 | 21.6% | 19.5% | +0.020 | +0.011 to +0.030 | $+961.40 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 173 | 91.3% | 72.8% | +0.186 | +0.143 to +0.228 | $+320.93 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1281 vs market 0.1283 -> **model is sharper**

## 1:00 left (6193 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4622 | 49.4% | 46.4% | +0.029 | +0.021 to +0.038 | $+1363.26 | PASSES |
| Lean (bet the side BTC is on now) | 3850 | 86.7% | 81.7% | +0.050 | +0.039 to +0.060 | $+1914.73 | PASSES |
| Edge (model beats the ask by 3c+) | 5458 | 14.8% | 11.9% | +0.030 | +0.023 to +0.037 | $+1623.23 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0823 vs market 0.0889 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6496, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6494, bias $-1.72, sd $35.36 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7177 | 3683 | 55% | 57% |
| 60%-70% | 6646 | 4032 | 65% | 70% |
| 70%-80% | 5294 | 3599 | 75% | 83% |
| 80%-90% | 10603 | 4865 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6482 | 29551 | 0.1537 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6530 (6482 with decision logging, v16+)
- Markets with a signal: 1873
- Alerts attempted: 862 · delivered: 846 · delivery failed: 16
- Simulated fills (quote available, size not verified): 225
- Expired alerts: 621 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 771 markets, would have won 532, +750.43 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 333 markets, would have won 266, +897.89 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 34 markets, would have won 26, +47.35 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 795/846 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6822 · valid comparisons: 6190
- Missing/untrusted: 143 sampling gaps (>6s hole or <20 samples), 451 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.99, typical gap $17.12, worst $559.71
- Coinbase would have named the wrong winner: 138/6190 (2.2%)
- Rounds settling within $10 of the target: 713, wrong winner 127 (18%)
- Rounds settling within $25 of the target: 1741, wrong winner 134 (8%)
- Rounds settling within $50 of the target: 3073, wrong winner 134 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 845 (goal: 300)
- Simulated paper trades: 225 · no-trade (expired/unconfirmed): 620
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 96/225 = 43% vs break-even 44.7% (price paid + fee)
- Paper P&L after fees: -192.85 at $10 a trade · max drawdown: -263.51

## Ticket speed (measured, not assumed)

- Tickets: 862
- Coinbase trade -> we received it: median 997 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 385)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 423/845 | 422 | 0 | +552.58 |
| 10s | 381/845 | 464 | 0 | +466.20 |
| 20s | 320/845 | 525 | 0 | +142.14 |
| 30s | 225/845 | 620 | 0 | -192.85 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 621 · loops: 1024487 · loops over 5s: 60 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

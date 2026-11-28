# polybot report

Updated 2026-11-28 22:17 UTC | 4710 checkpoints logged | 4506 graded | 952 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 904 settled rounds observed · 157 alerts (152 delivered) · **38 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 31/884 valid rounds (3.5%) where Coinbase points at the wrong winner · missing 50
2. **Model vs market accuracy (Brier, lower is better):** model 0.1584 vs market 0.1619 on 904 rounds -> model sharper
3. **Simulated profit after fees:** +35.10 on 38 trades of $10 · win rate 53% vs break-even 49%, 95% range per trade -2.77 to +4.62
4. **Quote available at simulated tap (size not verified):** 5s 53/152 · 10s 51/152 · 20s 44/152 · 30s 38/152
5. **Max drawdown:** -60.71
6. **Loop health and missing data:** 85 runs, stalls over 5s 15/140205 loops, longest BTC price gap 21.8s · checks with no market quote 104/4438 (book fallback used 1822) · bad close samples 20 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 38/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 38/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 95/152 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 38 tickets at every delay (right 20/38): 5s +30.17 · 10s +28.26 · 20s +33.35 · 30s +35.10. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 15, of which right 11/15. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (885 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 883 | 66.8% | 64.6% | +0.022 | -0.009 to +0.052 | $+192.31 | NO EDGE |
| Lean (bet the side BTC is on now) | 885 | 67.0% | 66.9% | +0.001 | -0.030 to +0.031 | $+7.89 | NO EDGE |
| Edge (model beats the ask by 3c+) | 458 | 50.9% | 42.9% | +0.080 | +0.038 to +0.121 | $+364.85 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 219 | 65.8% | 52.1% | +0.136 | +0.073 to +0.200 | $+298.59 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2069 vs market 0.2144 -> **model is sharper**

## 3:30 left (900 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 896 | 66.5% | 63.4% | +0.032 | +0.003 to +0.060 | $+283.74 | PASSES |
| Lean (bet the side BTC is on now) | 900 | 70.8% | 71.0% | -0.002 | -0.031 to +0.026 | $-20.39 | NO EDGE |
| Edge (model beats the ask by 3c+) | 518 | 38.0% | 35.2% | +0.028 | -0.009 to +0.065 | $+144.88 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 109 | 56.9% | 51.7% | +0.052 | -0.039 to +0.142 | $+56.38 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1917 vs market 0.1929 -> **model is sharper**

## 3:00 left (906 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 903 | 65.4% | 62.1% | +0.033 | +0.007 to +0.060 | $+301.20 | PASSES |
| Lean (bet the side BTC is on now) | 904 | 75.8% | 74.1% | +0.016 | -0.011 to +0.043 | $+147.33 | NO EDGE |
| Edge (model beats the ask by 3c+) | 556 | 35.3% | 31.0% | +0.042 | +0.009 to +0.075 | $+234.62 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 49 | 89.8% | 71.9% | +0.179 | +0.092 to +0.267 | $+87.86 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1674 vs market 0.1722 -> **model is sharper**

## 2:00 left (913 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 867 | 61.1% | 58.7% | +0.024 | +0.001 to +0.048 | $+210.36 | PASSES |
| Lean (bet the side BTC is on now) | 851 | 82.4% | 79.9% | +0.025 | +0.001 to +0.049 | $+212.74 | PASSES |
| Edge (model beats the ask by 3c+) | 675 | 23.1% | 21.2% | +0.019 | -0.006 to +0.044 | $+127.60 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 28 | 92.9% | 73.8% | +0.190 | +0.094 to +0.287 | $+53.23 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1272 vs market 0.1264 -> **market is sharper**

## 1:00 left (902 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 680 | 49.0% | 47.9% | +0.010 | -0.014 to +0.035 | $+70.87 | NO EDGE |
| Lean (bet the side BTC is on now) | 577 | 85.4% | 81.8% | +0.036 | +0.008 to +0.064 | $+207.56 | PASSES |
| Edge (model beats the ask by 3c+) | 798 | 15.5% | 12.3% | +0.033 | +0.014 to +0.052 | $+261.99 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0889 vs market 0.0952 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=952, bias $-0.04, sd $0.53 (set BASIS_SD near 1)
- spot at open: n=952, bias $-4.11, sd $21.43 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1117 | 569 | 55% | 57% |
| 60%-70% | 1012 | 609 | 65% | 69% |
| 70%-80% | 837 | 552 | 75% | 81% |
| 80%-90% | 1529 | 674 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 904 | 4326 | 0.1584 | 0.1619 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 952 (904 with decision logging, v16+)
- Markets with a signal: 359
- Alerts attempted: 157 · delivered: 152 · delivery failed: 5
- Simulated fills (quote available, size not verified): 38
- Expired alerts: 114 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 144 markets, would have won 97, +97.74 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 74 markets, would have won 56, +170.43 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 10 markets, would have won 7, +9.56 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 138/152 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 934 · valid comparisons: 884
- Missing/untrusted: 20 sampling gaps (>6s hole or <20 samples), 30 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-3.14, typical gap $4.15, worst $20.80
- Coinbase would have named the wrong winner: 31/884 (3.5%)
- Rounds settling within $10 of the target: 143, wrong winner 30 (21%)
- Rounds settling within $25 of the target: 341, wrong winner 31 (9%)
- Rounds settling within $50 of the target: 537, wrong winner 31 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 152 (goal: 300)
- Simulated paper trades: 38 · no-trade (expired/unconfirmed): 114
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 20/38 = 53% vs break-even 48.6% (price paid + fee)
- Paper P&L after fees: +35.10 at $10 a trade · max drawdown: -60.71

## Ticket speed (measured, not assumed)

- Tickets: 157
- Coinbase trade -> we received it: median 992 ms (worst 6396)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 70 ms (worst 240)
- Decision -> Discord accepted: median 1547 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 53/152 | 99 | 0 | +111.28 |
| 10s | 51/152 | 101 | 0 | +82.17 |
| 20s | 44/152 | 108 | 0 | +74.58 |
| 30s | 38/152 | 114 | 0 | +35.10 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 85 · loops: 140205 · loops over 5s: 15 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

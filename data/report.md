# polybot report

Updated 2026-11-28 23:12 UTC | 4763 checkpoints logged | 4559 graded | 963 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 915 settled rounds observed · 159 alerts (154 delivered) · **38 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 31/895 valid rounds (3.5%) where Coinbase points at the wrong winner · missing 50
2. **Model vs market accuracy (Brier, lower is better):** model 0.1587 vs market 0.1621 on 915 rounds -> model sharper
3. **Simulated profit after fees:** +35.10 on 38 trades of $10 · win rate 53% vs break-even 49%, 95% range per trade -2.77 to +4.62
4. **Quote available at simulated tap (size not verified):** 5s 53/154 · 10s 51/154 · 20s 44/154 · 30s 38/154
5. **Max drawdown:** -60.71
6. **Loop health and missing data:** 86 runs, stalls over 5s 15/141855 loops, longest BTC price gap 21.8s · checks with no market quote 104/4491 (book fallback used 1852) · bad close samples 20 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 38/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 38/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 97/154 delivered alerts (63%) vs average break-even 51% at the alert price.
- Same 38 tickets at every delay (right 20/38): 5s +30.17 · 10s +28.26 · 20s +33.35 · 30s +35.10. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 15, of which right 11/15. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (896 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 894 | 67.0% | 64.6% | +0.024 | -0.006 to +0.054 | $+212.45 | NO EDGE |
| Lean (bet the side BTC is on now) | 896 | 67.2% | 66.9% | +0.003 | -0.027 to +0.033 | $+28.03 | NO EDGE |
| Edge (model beats the ask by 3c+) | 464 | 50.9% | 42.9% | +0.079 | +0.038 to +0.121 | $+368.55 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 223 | 65.9% | 52.1% | +0.138 | +0.075 to +0.201 | $+307.95 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2068 vs market 0.2144 -> **model is sharper**

## 3:30 left (911 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 907 | 66.3% | 63.3% | +0.030 | +0.002 to +0.058 | $+271.64 | PASSES |
| Lean (bet the side BTC is on now) | 911 | 70.8% | 71.0% | -0.002 | -0.030 to +0.027 | $-14.57 | NO EDGE |
| Edge (model beats the ask by 3c+) | 522 | 37.7% | 35.2% | +0.025 | -0.012 to +0.062 | $+130.46 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 110 | 56.4% | 51.6% | +0.047 | -0.043 to +0.138 | $+52.15 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1919 vs market 0.1923 -> **model is sharper**

## 3:00 left (917 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 914 | 65.3% | 62.2% | +0.031 | +0.004 to +0.057 | $+281.06 | PASSES |
| Lean (bet the side BTC is on now) | 915 | 75.7% | 74.2% | +0.015 | -0.011 to +0.042 | $+141.50 | NO EDGE |
| Edge (model beats the ask by 3c+) | 564 | 34.9% | 31.0% | +0.039 | +0.006 to +0.072 | $+220.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 49 | 89.8% | 71.9% | +0.179 | +0.092 to +0.267 | $+87.86 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1680 vs market 0.1723 -> **model is sharper**

## 2:00 left (923 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 876 | 61.3% | 58.9% | +0.024 | +0.000 to +0.048 | $+210.12 | PASSES |
| Lean (bet the side BTC is on now) | 860 | 82.3% | 79.9% | +0.024 | +0.000 to +0.048 | $+208.01 | PASSES |
| Edge (model beats the ask by 3c+) | 683 | 23.0% | 21.2% | +0.018 | -0.007 to +0.042 | $+119.66 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 28 | 92.9% | 73.8% | +0.190 | +0.094 to +0.287 | $+53.23 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1276 vs market 0.1265 -> **market is sharper**

## 1:00 left (912 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 687 | 48.9% | 47.7% | +0.012 | -0.012 to +0.036 | $+80.42 | NO EDGE |
| Lean (bet the side BTC is on now) | 583 | 85.6% | 81.7% | +0.039 | +0.011 to +0.067 | $+229.13 | PASSES |
| Edge (model beats the ask by 3c+) | 806 | 15.6% | 12.2% | +0.034 | +0.016 to +0.053 | $+276.60 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0885 vs market 0.0963 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=963, bias $-0.04, sd $0.53 (set BASIS_SD near 1)
- spot at open: n=963, bias $-4.07, sd $21.32 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1124 | 574 | 55% | 57% |
| 60%-70% | 1031 | 617 | 65% | 70% |
| 70%-80% | 848 | 557 | 75% | 81% |
| 80%-90% | 1545 | 682 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 915 | 4379 | 0.1587 | 0.1621 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 963 (915 with decision logging, v16+)
- Markets with a signal: 364
- Alerts attempted: 159 · delivered: 154 · delivery failed: 5
- Simulated fills (quote available, size not verified): 38
- Expired alerts: 116 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 145 markets, would have won 97, +92.41 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 76 markets, would have won 57, +171.88 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 10 markets, would have won 7, +9.56 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 140/154 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 945 · valid comparisons: 895
- Missing/untrusted: 20 sampling gaps (>6s hole or <20 samples), 30 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-3.13, typical gap $4.13, worst $20.80
- Coinbase would have named the wrong winner: 31/895 (3.5%)
- Rounds settling within $10 of the target: 143, wrong winner 30 (21%)
- Rounds settling within $25 of the target: 345, wrong winner 31 (9%)
- Rounds settling within $50 of the target: 547, wrong winner 31 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 154 (goal: 300)
- Simulated paper trades: 38 · no-trade (expired/unconfirmed): 116
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 20/38 = 53% vs break-even 48.6% (price paid + fee)
- Paper P&L after fees: +35.10 at $10 a trade · max drawdown: -60.71

## Ticket speed (measured, not assumed)

- Tickets: 159
- Coinbase trade -> we received it: median 994 ms (worst 6396)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 240)
- Decision -> Discord accepted: median 1547 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 53/154 | 101 | 0 | +111.28 |
| 10s | 51/154 | 103 | 0 | +82.17 |
| 20s | 44/154 | 110 | 0 | +74.58 |
| 30s | 38/154 | 116 | 0 | +35.10 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 86 · loops: 141855 · loops over 5s: 15 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

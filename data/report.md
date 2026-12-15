# polybot report

Updated 2026-12-15 20:33 UTC | 26959 checkpoints logged | 25649 graded | 5482 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5434 settled rounds observed · 766 alerts (751 delivered) · **196 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 120/5193 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 477
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1582 on 5434 rounds -> model sharper
3. **Simulated profit after fees:** -125.73 on 196 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.29 to +1.00
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 196 trades at the live 0.11 coefficient -142.55 · zero fee -19.27. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 367/751 · 10s 335/751 · 20s 286/751 · 30s 196/751
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 516 runs, stalls over 5s 50/851260 loops, longest BTC price gap 21.8s · checks with no market quote 1198/26687 (book fallback used 10096) · bad close samples 108 · undelivered alerts 15 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 196/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 196/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 462/750 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 196 tickets at every delay (right 87/196): 5s -181.91 · 10s -188.10 · 20s -181.69 · 30s -125.73. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 171, of which right 120/171. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4879 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4839 | 66.3% | 65.6% | +0.006 | -0.007 to +0.019 | $+305.63 | NO EDGE |
| Lean (bet the side BTC is on now) | 4842 | 67.9% | 67.8% | +0.001 | -0.012 to +0.014 | $+50.39 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2400 | 44.7% | 38.0% | +0.066 | +0.049 to +0.084 | $+1594.37 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 921 | 64.0% | 50.7% | +0.133 | +0.102 to +0.163 | $+1222.37 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2096 -> **model is sharper**

## 3:30 left (5143 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5091 | 66.5% | 64.6% | +0.019 | +0.007 to +0.031 | $+951.91 | PASSES |
| Lean (bet the side BTC is on now) | 5097 | 72.7% | 72.0% | +0.008 | -0.004 to +0.019 | $+386.34 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2919 | 37.1% | 32.6% | +0.045 | +0.030 to +0.061 | $+1326.45 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 556 | 62.8% | 51.4% | +0.114 | +0.075 to +0.153 | $+633.05 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1837 vs market 0.1874 -> **model is sharper**

## 3:00 left (5196 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5118 | 66.3% | 63.5% | +0.028 | +0.017 to +0.039 | $+1430.22 | PASSES |
| Lean (bet the side BTC is on now) | 5125 | 75.9% | 75.3% | +0.005 | -0.006 to +0.017 | $+271.79 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3277 | 32.1% | 28.0% | +0.041 | +0.028 to +0.055 | $+1345.67 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 187 | 84.0% | 72.2% | +0.118 | +0.065 to +0.171 | $+220.53 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1655 vs market 0.1685 -> **model is sharper**

## 2:00 left (5238 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4881 | 61.7% | 59.6% | +0.021 | +0.011 to +0.031 | $+1009.07 | PASSES |
| Lean (bet the side BTC is on now) | 4800 | 82.4% | 80.3% | +0.022 | +0.012 to +0.032 | $+1048.09 | PASSES |
| Edge (model beats the ask by 3c+) | 3907 | 21.0% | 19.3% | +0.017 | +0.006 to +0.027 | $+651.90 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 136 | 91.9% | 73.1% | +0.188 | +0.142 to +0.235 | $+256.17 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1278 vs market 0.1274 -> **market is sharper**

## 1:00 left (5193 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3856 | 49.5% | 46.4% | +0.030 | +0.021 to +0.040 | $+1164.05 | PASSES |
| Lean (bet the side BTC is on now) | 3191 | 86.8% | 81.8% | +0.050 | +0.039 to +0.062 | $+1601.82 | PASSES |
| Edge (model beats the ask by 3c+) | 4576 | 14.7% | 11.7% | +0.030 | +0.022 to +0.037 | $+1355.85 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0812 vs market 0.0883 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5448, bias $-0.01, sd $0.22 (set BASIS_SD near 0)
- spot at open: n=5447, bias $-2.79, sd $32.80 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6275 | 3195 | 55% | 57% |
| 60%-70% | 5771 | 3470 | 65% | 70% |
| 70%-80% | 4595 | 3098 | 75% | 83% |
| 80%-90% | 8997 | 4092 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5434 | 25469 | 0.1544 | 0.1582 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5482 (5434 with decision logging, v16+)
- Markets with a signal: 1640
- Alerts attempted: 766 · delivered: 751 · delivery failed: 15
- Simulated fills (quote available, size not verified): 196
- Expired alerts: 555 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 664 markets, would have won 451, +592.18 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 290 markets, would have won 234, +807.55 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 700/751 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5670 · valid comparisons: 5193
- Missing/untrusted: 108 sampling gaps (>6s hole or <20 samples), 331 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.81, typical gap $7.48, worst $359.05
- Coinbase would have named the wrong winner: 120/5193 (2.3%)
- Rounds settling within $10 of the target: 580, wrong winner 114 (20%)
- Rounds settling within $25 of the target: 1425, wrong winner 120 (8%)
- Rounds settling within $50 of the target: 2535, wrong winner 120 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 750 (goal: 300)
- Simulated paper trades: 196 · no-trade (expired/unconfirmed): 554
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 87/196 = 44% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -125.73 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 766
- Coinbase trade -> we received it: median 990 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 367/750 | 383 | 0 | +581.17 |
| 10s | 335/750 | 415 | 0 | +514.32 |
| 20s | 286/750 | 464 | 0 | +247.94 |
| 30s | 196/750 | 554 | 0 | -125.73 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 516 · loops: 851260 · loops over 5s: 50 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

# polybot report

Updated 2026-12-15 17:42 UTC | 26802 checkpoints logged | 25489 graded | 5449 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5401 settled rounds observed · 764 alerts (749 delivered) · **196 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 120/5161 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 476
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1582 on 5401 rounds -> model sharper
3. **Simulated profit after fees:** -125.73 on 196 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.29 to +1.00
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 196 trades at the live 0.11 coefficient -142.55 · zero fee -19.27. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 365/749 · 10s 333/749 · 20s 284/749 · 30s 196/749
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 513 runs, stalls over 5s 50/846310 loops, longest BTC price gap 21.8s · checks with no market quote 1198/26530 (book fallback used 10010) · bad close samples 108 · undelivered alerts 15 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 196/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 196/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 460/748 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 196 tickets at every delay (right 87/196): 5s -181.91 · 10s -188.10 · 20s -181.69 · 30s -125.73. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 169, of which right 118/169. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4846 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4806 | 66.3% | 65.6% | +0.007 | -0.006 to +0.020 | $+325.43 | NO EDGE |
| Lean (bet the side BTC is on now) | 4809 | 68.0% | 67.8% | +0.001 | -0.012 to +0.014 | $+53.19 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2384 | 44.6% | 38.0% | +0.066 | +0.048 to +0.083 | $+1565.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 915 | 63.7% | 50.7% | +0.130 | +0.099 to +0.161 | $+1190.23 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2095 -> **model is sharper**

## 3:30 left (5111 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5059 | 66.4% | 64.5% | +0.018 | +0.006 to +0.030 | $+924.36 | PASSES |
| Lean (bet the side BTC is on now) | 5065 | 72.7% | 72.0% | +0.007 | -0.005 to +0.019 | $+365.37 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2903 | 37.2% | 32.6% | +0.046 | +0.031 to +0.061 | $+1338.23 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 556 | 62.8% | 51.4% | +0.114 | +0.075 to +0.153 | $+633.05 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1836 vs market 0.1875 -> **model is sharper**

## 3:00 left (5164 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5087 | 66.3% | 63.5% | +0.028 | +0.017 to +0.039 | $+1426.45 | PASSES |
| Lean (bet the side BTC is on now) | 5094 | 75.9% | 75.3% | +0.005 | -0.006 to +0.017 | $+269.18 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3254 | 32.2% | 28.0% | +0.042 | +0.028 to +0.055 | $+1365.60 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 187 | 84.0% | 72.2% | +0.118 | +0.065 to +0.171 | $+220.53 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1654 vs market 0.1685 -> **model is sharper**

## 2:00 left (5206 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4851 | 61.7% | 59.6% | +0.021 | +0.011 to +0.031 | $+1002.96 | PASSES |
| Lean (bet the side BTC is on now) | 4771 | 82.5% | 80.3% | +0.022 | +0.012 to +0.032 | $+1047.42 | PASSES |
| Edge (model beats the ask by 3c+) | 3887 | 21.0% | 19.4% | +0.017 | +0.007 to +0.027 | $+653.20 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 136 | 91.9% | 73.1% | +0.188 | +0.142 to +0.235 | $+256.17 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1278 vs market 0.1274 -> **market is sharper**

## 1:00 left (5162 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3833 | 49.5% | 46.5% | +0.030 | +0.021 to +0.040 | $+1164.78 | PASSES |
| Lean (bet the side BTC is on now) | 3171 | 86.8% | 81.8% | +0.050 | +0.039 to +0.062 | $+1591.16 | PASSES |
| Edge (model beats the ask by 3c+) | 4549 | 14.7% | 11.7% | +0.030 | +0.022 to +0.037 | $+1354.24 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0814 vs market 0.0885 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5415, bias $-0.01, sd $0.22 (set BASIS_SD near 0)
- spot at open: n=5414, bias $-2.85, sd $32.78 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6230 | 3174 | 55% | 57% |
| 60%-70% | 5742 | 3451 | 65% | 70% |
| 70%-80% | 4562 | 3076 | 75% | 83% |
| 80%-90% | 8944 | 4069 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5401 | 25309 | 0.1544 | 0.1582 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5449 (5401 with decision logging, v16+)
- Markets with a signal: 1634
- Alerts attempted: 764 · delivered: 749 · delivery failed: 15
- Simulated fills (quote available, size not verified): 196
- Expired alerts: 553 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 663 markets, would have won 450, +586.31 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 287 markets, would have won 231, +791.53 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 698/749 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5637 · valid comparisons: 5161
- Missing/untrusted: 108 sampling gaps (>6s hole or <20 samples), 330 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.82, typical gap $7.50, worst $359.05
- Coinbase would have named the wrong winner: 120/5161 (2.3%)
- Rounds settling within $10 of the target: 579, wrong winner 114 (20%)
- Rounds settling within $25 of the target: 1422, wrong winner 120 (8%)
- Rounds settling within $50 of the target: 2523, wrong winner 120 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 748 (goal: 300)
- Simulated paper trades: 196 · no-trade (expired/unconfirmed): 552
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 87/196 = 44% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -125.73 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 764
- Coinbase trade -> we received it: median 990 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 365/748 | 383 | 0 | +556.86 |
| 10s | 333/748 | 415 | 0 | +490.01 |
| 20s | 284/748 | 464 | 0 | +223.63 |
| 30s | 196/748 | 552 | 0 | -125.73 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 513 · loops: 846310 · loops over 5s: 50 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

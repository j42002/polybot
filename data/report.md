# polybot report

Updated 2026-12-13 12:34 UTC | 23877 checkpoints logged | 22639 graded | 4851 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4803 settled rounds observed · 710 alerts (697 delivered) · **185 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 112/4594 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 427
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1584 on 4803 rounds -> model sharper
3. **Simulated profit after fees:** -96.22 on 185 trades of $10 · win rate 45% vs break-even 45%, 95% range per trade -2.22 to +1.18
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 185 trades at the live 0.11 coefficient -112.05 · zero fee +3.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 326/697 · 10s 302/697 · 20s 258/697 · 30s 185/697
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 457 runs, stalls over 5s 44/753926 loops, longest BTC price gap 21.8s · checks with no market quote 1125/23605 (book fallback used 8804) · bad close samples 95 · undelivered alerts 13 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 185/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 185/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 427/696 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 185 tickets at every delay (right 83/185): 5s -152.76 · 10s -158.89 · 20s -152.34 · 30s -96.22. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 141, of which right 95/141. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4281 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4241 | 65.7% | 65.5% | +0.003 | -0.011 to +0.016 | $+109.11 | NO EDGE |
| Lean (bet the side BTC is on now) | 4244 | 67.7% | 67.7% | +0.000 | -0.013 to +0.014 | $+20.70 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2136 | 45.1% | 38.2% | +0.069 | +0.050 to +0.088 | $+1474.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 837 | 63.3% | 50.5% | +0.128 | +0.096 to +0.160 | $+1070.91 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2046 vs market 0.2113 -> **model is sharper**

## 3:30 left (4537 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4485 | 66.3% | 64.4% | +0.019 | +0.006 to +0.032 | $+852.31 | PASSES |
| Lean (bet the side BTC is on now) | 4491 | 72.5% | 71.8% | +0.008 | -0.005 to +0.020 | $+346.03 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2587 | 38.2% | 33.1% | +0.051 | +0.035 to +0.067 | $+1313.05 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 505 | 63.2% | 51.6% | +0.115 | +0.075 to +0.156 | $+582.81 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1838 vs market 0.1881 -> **model is sharper**

## 3:00 left (4588 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4512 | 66.4% | 63.5% | +0.029 | +0.017 to +0.041 | $+1308.57 | PASSES |
| Lean (bet the side BTC is on now) | 4518 | 75.6% | 75.1% | +0.004 | -0.008 to +0.016 | $+200.01 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2897 | 32.4% | 28.3% | +0.042 | +0.027 to +0.056 | $+1202.82 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 173 | 85.0% | 72.0% | +0.130 | +0.076 to +0.184 | $+224.83 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1687 -> **model is sharper**

## 2:00 left (4637 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4307 | 61.7% | 59.4% | +0.023 | +0.012 to +0.033 | $+982.32 | PASSES |
| Lean (bet the side BTC is on now) | 4231 | 82.6% | 80.1% | +0.025 | +0.014 to +0.036 | $+1052.99 | PASSES |
| Edge (model beats the ask by 3c+) | 3466 | 21.2% | 19.6% | +0.016 | +0.006 to +0.027 | $+570.27 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 123 | 91.9% | 73.1% | +0.188 | +0.139 to +0.237 | $+231.36 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1271 vs market 0.1268 -> **market is sharper**

## 1:00 left (4596 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3411 | 49.4% | 46.4% | +0.030 | +0.020 to +0.041 | $+1034.57 | PASSES |
| Lean (bet the side BTC is on now) | 2813 | 87.0% | 81.5% | +0.054 | +0.042 to +0.066 | $+1522.90 | PASSES |
| Edge (model beats the ask by 3c+) | 4045 | 14.6% | 11.8% | +0.028 | +0.021 to +0.036 | $+1149.21 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0809 vs market 0.0878 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4817, bias $-0.01, sd $0.24 (set BASIS_SD near 0)
- spot at open: n=4816, bias $-3.19, sd $33.96 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5564 | 2839 | 55% | 57% |
| 60%-70% | 5056 | 3060 | 65% | 71% |
| 70%-80% | 4051 | 2728 | 75% | 83% |
| 80%-90% | 7957 | 3620 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4803 | 22459 | 0.1544 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4851 (4803 with decision logging, v16+)
- Markets with a signal: 1486
- Alerts attempted: 710 · delivered: 697 · delivery failed: 13
- Simulated fills (quote available, size not verified): 185
- Expired alerts: 512 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 590 markets, would have won 403, +536.14 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 264 markets, would have won 212, +730.76 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 28 markets, would have won 20, +27.53 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 648/697 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5021 · valid comparisons: 4594
- Missing/untrusted: 95 sampling gaps (>6s hole or <20 samples), 294 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.20, typical gap $7.79, worst $359.05
- Coinbase would have named the wrong winner: 112/4594 (2.4%)
- Rounds settling within $10 of the target: 511, wrong winner 106 (21%)
- Rounds settling within $25 of the target: 1261, wrong winner 112 (9%)
- Rounds settling within $50 of the target: 2224, wrong winner 112 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 696 (goal: 300)
- Simulated paper trades: 185 · no-trade (expired/unconfirmed): 511
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 83/185 = 45% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -96.22 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 710
- Coinbase trade -> we received it: median 987 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 72 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 326/696 | 370 | 0 | +387.10 |
| 10s | 302/696 | 394 | 0 | +368.83 |
| 20s | 258/696 | 438 | 0 | +139.31 |
| 30s | 185/696 | 511 | 0 | -96.22 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 457 · loops: 753926 · loops over 5s: 44 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

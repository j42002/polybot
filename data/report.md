# polybot report

Updated 2026-12-18 04:33 UTC | 29777 checkpoints logged | 28108 graded | 6058 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6010 settled rounds observed · 824 alerts (808 delivered) · **213 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 126/5739 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 579
2. **Model vs market accuracy (Brier, lower is better):** model 0.1545 vs market 0.1584 on 6010 rounds -> model sharper
3. **Simulated profit after fees:** -177.00 on 213 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.42 to +0.76
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 213 trades at the live 0.11 coefficient -195.34 · zero fee -60.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 404/808 · 10s 364/808 · 20s 307/808 · 30s 213/808
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 575 runs, stalls over 5s 54/948600 loops, longest BTC price gap 21.8s · checks with no market quote 1557/29505 (book fallback used 10930) · bad close samples 121 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 213/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 213/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 496/807 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 213 tickets at every delay (right 92/213): 5s -246.42 · 10s -252.59 · 20s -246.13 · 30s -177.00. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 191, of which right 133/191. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5313 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5273 | 65.9% | 65.7% | +0.002 | -0.010 to +0.014 | $+103.29 | NO EDGE |
| Lean (bet the side BTC is on now) | 5276 | 68.0% | 67.9% | +0.001 | -0.011 to +0.013 | $+51.24 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2602 | 44.2% | 37.9% | +0.063 | +0.046 to +0.080 | $+1645.03 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 990 | 63.7% | 50.6% | +0.131 | +0.102 to +0.161 | $+1298.08 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2093 -> **model is sharper**

## 3:30 left (5593 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5540 | 65.9% | 64.6% | +0.013 | +0.002 to +0.024 | $+725.21 | PASSES |
| Lean (bet the side BTC is on now) | 5546 | 72.6% | 72.0% | +0.005 | -0.006 to +0.017 | $+304.16 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3173 | 36.8% | 32.3% | +0.045 | +0.030 to +0.060 | $+1426.94 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 594 | 63.0% | 51.1% | +0.119 | +0.081 to +0.156 | $+704.97 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1845 vs market 0.1882 -> **model is sharper**

## 3:00 left (5664 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5583 | 66.2% | 63.7% | +0.025 | +0.015 to +0.036 | $+1422.74 | PASSES |
| Lean (bet the side BTC is on now) | 5591 | 75.9% | 75.4% | +0.005 | -0.006 to +0.015 | $+265.43 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3552 | 31.8% | 27.8% | +0.040 | +0.027 to +0.053 | $+1419.03 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 205 | 84.4% | 72.2% | +0.122 | +0.071 to +0.172 | $+249.12 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1657 vs market 0.1686 -> **model is sharper**

## 2:00 left (5797 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5407 | 62.0% | 59.6% | +0.023 | +0.014 to +0.033 | $+1258.76 | PASSES |
| Lean (bet the side BTC is on now) | 5321 | 82.4% | 80.3% | +0.021 | +0.012 to +0.031 | $+1142.50 | PASSES |
| Edge (model beats the ask by 3c+) | 4346 | 21.4% | 19.3% | +0.021 | +0.011 to +0.030 | $+894.11 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 154 | 91.6% | 72.7% | +0.189 | +0.144 to +0.234 | $+290.99 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1280 vs market 0.1285 -> **model is sharper**

## 1:00 left (5741 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4273 | 49.2% | 46.4% | +0.028 | +0.019 to +0.037 | $+1205.76 | PASSES |
| Lean (bet the side BTC is on now) | 3546 | 86.7% | 81.9% | +0.048 | +0.037 to +0.059 | $+1705.90 | PASSES |
| Edge (model beats the ask by 3c+) | 5058 | 14.8% | 11.8% | +0.030 | +0.023 to +0.037 | $+1539.78 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0818 vs market 0.0890 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6024, bias $-0.01, sd $0.21 (set BASIS_SD near 0)
- spot at open: n=6023, bias $-2.67, sd $31.98 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6834 | 3496 | 55% | 58% |
| 60%-70% | 6335 | 3820 | 65% | 70% |
| 70%-80% | 5023 | 3397 | 75% | 83% |
| 80%-90% | 9905 | 4519 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6010 | 27928 | 0.1545 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6058 (6010 with decision logging, v16+)
- Markets with a signal: 1773
- Alerts attempted: 824 · delivered: 808 · delivery failed: 16
- Simulated fills (quote available, size not verified): 213
- Expired alerts: 595 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 727 markets, would have won 499, +695.89 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 309 markets, would have won 249, +853.30 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 757/808 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6318 · valid comparisons: 5739
- Missing/untrusted: 121 sampling gaps (>6s hole or <20 samples), 420 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.72, typical gap $7.18, worst $359.05
- Coinbase would have named the wrong winner: 126/5739 (2.2%)
- Rounds settling within $10 of the target: 644, wrong winner 120 (19%)
- Rounds settling within $25 of the target: 1584, wrong winner 126 (8%)
- Rounds settling within $50 of the target: 2806, wrong winner 126 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 807 (goal: 300)
- Simulated paper trades: 213 · no-trade (expired/unconfirmed): 594
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 92/213 = 43% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -177.00 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 824
- Coinbase trade -> we received it: median 990 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 385)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 404/807 | 403 | 0 | +571.19 |
| 10s | 364/807 | 443 | 0 | +463.36 |
| 20s | 307/807 | 500 | 0 | +185.12 |
| 30s | 213/807 | 594 | 0 | -177.00 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 575 · loops: 948600 · loops over 5s: 54 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

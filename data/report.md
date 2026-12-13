# polybot report

Updated 2026-12-13 18:16 UTC | 24188 checkpoints logged | 22932 graded | 4914 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4866 settled rounds observed · 718 alerts (704 delivered) · **186 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 114/4653 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 434
2. **Model vs market accuracy (Brier, lower is better):** model 0.1547 vs market 0.1587 on 4866 rounds -> model sharper
3. **Simulated profit after fees:** -86.30 on 186 trades of $10 · win rate 45% vs break-even 45%, 95% range per trade -2.16 to +1.23
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 186 trades at the live 0.11 coefficient -102.20 · zero fee +14.29. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 333/704 · 10s 307/704 · 20s 262/704 · 30s 186/704
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 463 runs, stalls over 5s 47/763819 loops, longest BTC price gap 21.8s · checks with no market quote 1142/23916 (book fallback used 8903) · bad close samples 98 · undelivered alerts 14 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 186/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 186/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 431/703 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 186 tickets at every delay (right 84/186): 5s -142.84 · 10s -148.97 · 20s -142.42 · 30s -86.30. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 147, of which right 98/147. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4338 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4298 | 65.7% | 65.5% | +0.002 | -0.012 to +0.016 | $+86.34 | NO EDGE |
| Lean (bet the side BTC is on now) | 4301 | 67.5% | 67.7% | -0.001 | -0.015 to +0.013 | $-51.74 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2159 | 45.2% | 38.2% | +0.070 | +0.051 to +0.089 | $+1515.09 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 847 | 63.5% | 50.5% | +0.130 | +0.098 to +0.162 | $+1098.69 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2049 vs market 0.2116 -> **model is sharper**

## 3:30 left (4595 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4543 | 66.3% | 64.3% | +0.019 | +0.007 to +0.032 | $+885.08 | PASSES |
| Lean (bet the side BTC is on now) | 4549 | 72.5% | 71.7% | +0.007 | -0.005 to +0.020 | $+324.59 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2618 | 38.3% | 33.0% | +0.053 | +0.037 to +0.069 | $+1378.73 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 510 | 63.1% | 51.6% | +0.115 | +0.075 to +0.156 | $+588.19 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1887 -> **model is sharper**

## 3:00 left (4648 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4572 | 66.3% | 63.4% | +0.029 | +0.017 to +0.041 | $+1336.73 | PASSES |
| Lean (bet the side BTC is on now) | 4578 | 75.5% | 75.1% | +0.004 | -0.008 to +0.016 | $+184.79 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2934 | 32.6% | 28.3% | +0.043 | +0.029 to +0.057 | $+1261.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 176 | 84.1% | 72.0% | +0.121 | +0.067 to +0.176 | $+213.33 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1662 vs market 0.1693 -> **model is sharper**

## 2:00 left (4696 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4365 | 61.8% | 59.4% | +0.023 | +0.013 to +0.034 | $+1016.18 | PASSES |
| Lean (bet the side BTC is on now) | 4289 | 82.7% | 80.1% | +0.025 | +0.014 to +0.036 | $+1081.48 | PASSES |
| Edge (model beats the ask by 3c+) | 3511 | 21.2% | 19.6% | +0.016 | +0.005 to +0.027 | $+568.55 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 124 | 91.9% | 73.1% | +0.189 | +0.140 to +0.237 | $+234.16 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1273 vs market 0.1269 -> **market is sharper**

## 1:00 left (4655 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3457 | 49.6% | 46.5% | +0.031 | +0.020 to +0.041 | $+1058.55 | PASSES |
| Lean (bet the side BTC is on now) | 2857 | 87.0% | 81.6% | +0.054 | +0.042 to +0.066 | $+1533.51 | PASSES |
| Edge (model beats the ask by 3c+) | 4095 | 14.6% | 11.8% | +0.028 | +0.020 to +0.036 | $+1147.10 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0809 vs market 0.0876 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4880, bias $-0.01, sd $0.24 (set BASIS_SD near 0)
- spot at open: n=4879, bias $-3.13, sd $33.79 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5646 | 2874 | 55% | 57% |
| 60%-70% | 5120 | 3097 | 65% | 70% |
| 70%-80% | 4106 | 2763 | 75% | 83% |
| 80%-90% | 8049 | 3669 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4866 | 22752 | 0.1547 | 0.1587 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4914 (4866 with decision logging, v16+)
- Markets with a signal: 1504
- Alerts attempted: 718 · delivered: 704 · delivery failed: 14
- Simulated fills (quote available, size not verified): 186
- Expired alerts: 518 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 597 markets, would have won 407, +534.61 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 267 markets, would have won 215, +743.61 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 28 markets, would have won 20, +27.53 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 653/704 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5087 · valid comparisons: 4653
- Missing/untrusted: 98 sampling gaps (>6s hole or <20 samples), 298 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.12, typical gap $7.78, worst $359.05
- Coinbase would have named the wrong winner: 114/4653 (2.5%)
- Rounds settling within $10 of the target: 516, wrong winner 108 (21%)
- Rounds settling within $25 of the target: 1284, wrong winner 114 (9%)
- Rounds settling within $50 of the target: 2268, wrong winner 114 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 703 (goal: 300)
- Simulated paper trades: 186 · no-trade (expired/unconfirmed): 517
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 84/186 = 45% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -86.30 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 718
- Coinbase trade -> we received it: median 987 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 72 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 333/703 | 370 | 0 | +400.12 |
| 10s | 307/703 | 396 | 0 | +379.59 |
| 20s | 262/703 | 441 | 0 | +160.36 |
| 30s | 186/703 | 517 | 0 | -86.30 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 463 · loops: 763819 · loops over 5s: 47 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

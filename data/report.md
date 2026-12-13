# polybot report

Updated 2026-12-13 21:07 UTC | 24344 checkpoints logged | 23069 graded | 4945 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4897 settled rounds observed · 721 alerts (707 delivered) · **188 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 114/4683 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 437
2. **Model vs market accuracy (Brier, lower is better):** model 0.1548 vs market 0.1588 on 4897 rounds -> model sharper
3. **Simulated profit after fees:** -83.81 on 188 trades of $10 · win rate 45% vs break-even 45%, 95% range per trade -2.13 to +1.24
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 188 trades at the live 0.11 coefficient -99.92 · zero fee +18.10. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 336/707 · 10s 310/707 · 20s 265/707 · 30s 188/707
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 466 runs, stalls over 5s 47/768769 loops, longest BTC price gap 21.8s · checks with no market quote 1161/24072 (book fallback used 8968) · bad close samples 98 · undelivered alerts 14 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 188/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 188/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 433/706 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 188 tickets at every delay (right 85/188): 5s -140.15 · 10s -146.28 · 20s -139.73 · 30s -83.81. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 148, of which right 99/148. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4365 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4325 | 65.7% | 65.4% | +0.002 | -0.011 to +0.016 | $+94.92 | NO EDGE |
| Lean (bet the side BTC is on now) | 4328 | 67.6% | 67.7% | -0.001 | -0.015 to +0.013 | $-42.85 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2170 | 45.1% | 38.2% | +0.069 | +0.050 to +0.088 | $+1502.03 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 851 | 63.5% | 50.5% | +0.129 | +0.097 to +0.161 | $+1098.45 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2049 vs market 0.2115 -> **model is sharper**

## 3:30 left (4622 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4570 | 66.3% | 64.3% | +0.020 | +0.007 to +0.032 | $+905.18 | PASSES |
| Lean (bet the side BTC is on now) | 4576 | 72.5% | 71.8% | +0.007 | -0.005 to +0.020 | $+324.72 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2634 | 38.3% | 33.0% | +0.052 | +0.036 to +0.069 | $+1381.64 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 513 | 63.0% | 51.6% | +0.114 | +0.073 to +0.154 | $+583.82 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1887 -> **model is sharper**

## 3:00 left (4674 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4597 | 66.3% | 63.4% | +0.029 | +0.017 to +0.041 | $+1344.72 | PASSES |
| Lean (bet the side BTC is on now) | 4604 | 75.6% | 75.1% | +0.005 | -0.007 to +0.016 | $+209.20 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2949 | 32.7% | 28.3% | +0.044 | +0.030 to +0.058 | $+1292.05 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 176 | 84.1% | 72.0% | +0.121 | +0.067 to +0.176 | $+213.33 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1694 -> **model is sharper**

## 2:00 left (4724 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4392 | 61.7% | 59.4% | +0.023 | +0.013 to +0.034 | $+1015.22 | PASSES |
| Lean (bet the side BTC is on now) | 4316 | 82.6% | 80.2% | +0.025 | +0.014 to +0.036 | $+1072.23 | PASSES |
| Edge (model beats the ask by 3c+) | 3531 | 21.2% | 19.6% | +0.016 | +0.006 to +0.027 | $+579.43 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 124 | 91.9% | 73.1% | +0.189 | +0.140 to +0.237 | $+234.16 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1273 vs market 0.1270 -> **market is sharper**

## 1:00 left (4684 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3478 | 49.6% | 46.5% | +0.030 | +0.020 to +0.040 | $+1051.16 | PASSES |
| Lean (bet the side BTC is on now) | 2874 | 86.9% | 81.6% | +0.053 | +0.040 to +0.065 | $+1510.11 | PASSES |
| Edge (model beats the ask by 3c+) | 4120 | 14.6% | 11.8% | +0.029 | +0.021 to +0.036 | $+1177.95 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0813 vs market 0.0882 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4911, bias $-0.01, sd $0.23 (set BASIS_SD near 0)
- spot at open: n=4910, bias $-3.12, sd $33.70 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5678 | 2892 | 55% | 57% |
| 60%-70% | 5151 | 3116 | 65% | 70% |
| 70%-80% | 4138 | 2783 | 75% | 83% |
| 80%-90% | 8091 | 3689 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4897 | 22889 | 0.1548 | 0.1588 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4945 (4897 with decision logging, v16+)
- Markets with a signal: 1511
- Alerts attempted: 721 · delivered: 707 · delivery failed: 14
- Simulated fills (quote available, size not verified): 188
- Expired alerts: 519 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 600 markets, would have won 408, +527.61 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 268 markets, would have won 215, +738.98 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 28 markets, would have won 20, +27.53 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 656/707 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5120 · valid comparisons: 4683
- Missing/untrusted: 98 sampling gaps (>6s hole or <20 samples), 301 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.10, typical gap $7.76, worst $359.05
- Coinbase would have named the wrong winner: 114/4683 (2.4%)
- Rounds settling within $10 of the target: 522, wrong winner 108 (21%)
- Rounds settling within $25 of the target: 1300, wrong winner 114 (9%)
- Rounds settling within $50 of the target: 2293, wrong winner 114 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 706 (goal: 300)
- Simulated paper trades: 188 · no-trade (expired/unconfirmed): 518
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 85/188 = 45% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -83.81 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 721
- Coinbase trade -> we received it: median 987 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 72 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 336/706 | 370 | 0 | +413.58 |
| 10s | 310/706 | 396 | 0 | +393.05 |
| 20s | 265/706 | 441 | 0 | +173.82 |
| 30s | 188/706 | 518 | 0 | -83.81 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 466 · loops: 768769 · loops over 5s: 47 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

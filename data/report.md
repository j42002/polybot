# polybot report

Updated 2026-12-15 12:58 UTC | 26540 checkpoints logged | 25232 graded | 5396 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5348 settled rounds observed · 757 alerts (742 delivered) · **194 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 120/5111 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 471
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1581 on 5348 rounds -> model sharper
3. **Simulated profit after fees:** -147.35 on 194 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.41 to +0.90
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 194 trades at the live 0.11 coefficient -164.02 · zero fee -41.90. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 359/742 · 10s 329/742 · 20s 282/742 · 30s 194/742
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 508 runs, stalls over 5s 50/838060 loops, longest BTC price gap 21.8s · checks with no market quote 1198/26268 (book fallback used 9906) · bad close samples 107 · undelivered alerts 15 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 194/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 194/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 454/741 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 194 tickets at every delay (right 85/194): 5s -203.53 · 10s -209.72 · 20s -203.31 · 30s -147.35. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 165, of which right 114/165. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4794 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4754 | 66.3% | 65.6% | +0.007 | -0.006 to +0.020 | $+333.41 | NO EDGE |
| Lean (bet the side BTC is on now) | 4757 | 67.9% | 67.8% | +0.001 | -0.012 to +0.014 | $+34.35 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2355 | 44.6% | 38.1% | +0.065 | +0.047 to +0.083 | $+1532.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 903 | 63.6% | 50.7% | +0.129 | +0.098 to +0.159 | $+1161.84 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2095 -> **model is sharper**

## 3:30 left (5059 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5007 | 66.4% | 64.5% | +0.019 | +0.007 to +0.031 | $+950.12 | PASSES |
| Lean (bet the side BTC is on now) | 5013 | 72.6% | 71.9% | +0.007 | -0.005 to +0.019 | $+355.40 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2872 | 37.2% | 32.7% | +0.046 | +0.030 to +0.061 | $+1309.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 554 | 62.6% | 51.4% | +0.112 | +0.073 to +0.152 | $+622.92 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1837 vs market 0.1875 -> **model is sharper**

## 3:00 left (5112 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5035 | 66.3% | 63.5% | +0.028 | +0.017 to +0.039 | $+1398.17 | PASSES |
| Lean (bet the side BTC is on now) | 5042 | 75.8% | 75.3% | +0.006 | -0.006 to +0.017 | $+278.42 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3219 | 32.3% | 28.1% | +0.042 | +0.029 to +0.056 | $+1360.69 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 186 | 83.9% | 72.1% | +0.117 | +0.064 to +0.171 | $+218.12 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1654 vs market 0.1685 -> **model is sharper**

## 2:00 left (5155 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4805 | 61.7% | 59.5% | +0.022 | +0.012 to +0.032 | $+1050.56 | PASSES |
| Lean (bet the side BTC is on now) | 4725 | 82.5% | 80.3% | +0.023 | +0.013 to +0.033 | $+1078.36 | PASSES |
| Edge (model beats the ask by 3c+) | 3850 | 21.0% | 19.4% | +0.016 | +0.006 to +0.026 | $+619.10 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 133 | 91.7% | 73.1% | +0.186 | +0.138 to +0.234 | $+247.58 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1275 vs market 0.1270 -> **market is sharper**

## 1:00 left (5112 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3792 | 49.5% | 46.5% | +0.030 | +0.020 to +0.040 | $+1142.57 | PASSES |
| Lean (bet the side BTC is on now) | 3139 | 86.8% | 81.8% | +0.051 | +0.039 to +0.062 | $+1596.86 | PASSES |
| Edge (model beats the ask by 3c+) | 4502 | 14.7% | 11.7% | +0.029 | +0.022 to +0.037 | $+1312.24 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0813 vs market 0.0883 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5362, bias $-0.01, sd $0.22 (set BASIS_SD near 0)
- spot at open: n=5361, bias $-2.80, sd $32.77 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6176 | 3144 | 55% | 57% |
| 60%-70% | 5683 | 3417 | 65% | 70% |
| 70%-80% | 4509 | 3039 | 75% | 83% |
| 80%-90% | 8853 | 4028 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5348 | 25052 | 0.1544 | 0.1581 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5396 (5348 with decision logging, v16+)
- Markets with a signal: 1618
- Alerts attempted: 757 · delivered: 742 · delivery failed: 15
- Simulated fills (quote available, size not verified): 194
- Expired alerts: 548 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 656 markets, would have won 445, +578.42 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 284 markets, would have won 228, +778.61 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 30 markets, would have won 22, +33.90 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 691/742 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5582 · valid comparisons: 5111
- Missing/untrusted: 107 sampling gaps (>6s hole or <20 samples), 326 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.83, typical gap $7.53, worst $359.05
- Coinbase would have named the wrong winner: 120/5111 (2.3%)
- Rounds settling within $10 of the target: 575, wrong winner 114 (20%)
- Rounds settling within $25 of the target: 1411, wrong winner 120 (9%)
- Rounds settling within $50 of the target: 2506, wrong winner 120 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 741 (goal: 300)
- Simulated paper trades: 194 · no-trade (expired/unconfirmed): 547
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 85/194 = 44% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -147.35 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 757
- Coinbase trade -> we received it: median 992 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 359/741 | 382 | 0 | +492.63 |
| 10s | 329/741 | 412 | 0 | +446.91 |
| 20s | 282/741 | 459 | 0 | +202.01 |
| 30s | 194/741 | 547 | 0 | -147.35 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 508 · loops: 838060 · loops over 5s: 50 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

# polybot report

Updated 2026-12-10 03:57 UTC | 19598 checkpoints logged | 18882 graded | 3993 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3945 settled rounds observed · 600 alerts (592 delivered) · **154 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 94/3769 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 317
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1583 on 3945 rounds -> model sharper
3. **Simulated profit after fees:** -189.45 on 154 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.08 to +0.62
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 154 trades at the live 0.11 coefficient -202.70 · zero fee -105.66. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 268/592 · 10s 248/592 · 20s 211/592 · 30s 154/592
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 372 runs, stalls over 5s 33/613707 loops, longest BTC price gap 21.8s · checks with no market quote 602/19326 (book fallback used 7419) · bad close samples 77 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 154/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 154/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 358/591 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 154 tickets at every delay (right 64/154): 5s -228.51 · 10s -236.30 · 20s -223.62 · 30s -189.45. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 114, of which right 80/114. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3606 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3569 | 66.2% | 65.5% | +0.007 | -0.008 to +0.022 | $+253.65 | NO EDGE |
| Lean (bet the side BTC is on now) | 3572 | 67.9% | 67.6% | +0.003 | -0.012 to +0.018 | $+92.87 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1819 | 44.7% | 38.2% | +0.066 | +0.045 to +0.086 | $+1193.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 722 | 62.9% | 50.6% | +0.123 | +0.088 to +0.157 | $+886.13 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2043 vs market 0.2112 -> **model is sharper**

## 3:30 left (3817 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3769 | 66.4% | 64.4% | +0.019 | +0.006 to +0.033 | $+726.79 | PASSES |
| Lean (bet the side BTC is on now) | 3775 | 72.8% | 71.7% | +0.011 | -0.003 to +0.024 | $+404.92 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2194 | 37.8% | 32.9% | +0.049 | +0.031 to +0.067 | $+1075.82 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 424 | 62.5% | 51.3% | +0.112 | +0.067 to +0.156 | $+473.10 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1830 vs market 0.1872 -> **model is sharper**

## 3:00 left (3841 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3774 | 67.0% | 63.8% | +0.033 | +0.020 to +0.045 | $+1227.27 | PASSES |
| Lean (bet the side BTC is on now) | 3778 | 76.0% | 75.4% | +0.006 | -0.007 to +0.019 | $+242.97 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2435 | 31.6% | 28.1% | +0.035 | +0.020 to +0.051 | $+858.26 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 150 | 87.3% | 72.4% | +0.149 | +0.095 to +0.203 | $+223.75 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1646 vs market 0.1668 -> **model is sharper**

## 2:00 left (3838 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3543 | 61.5% | 59.2% | +0.023 | +0.011 to +0.035 | $+806.69 | PASSES |
| Lean (bet the side BTC is on now) | 3475 | 82.2% | 80.3% | +0.020 | +0.008 to +0.032 | $+685.71 | PASSES |
| Edge (model beats the ask by 3c+) | 2888 | 20.6% | 19.1% | +0.015 | +0.003 to +0.027 | $+425.49 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 97 | 90.7% | 73.0% | +0.177 | +0.119 to +0.236 | $+172.02 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1271 vs market 0.1262 -> **market is sharper**

## 1:00 left (3780 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2777 | 49.2% | 45.8% | +0.034 | +0.023 to +0.046 | $+952.13 | PASSES |
| Lean (bet the side BTC is on now) | 2269 | 86.5% | 81.3% | +0.051 | +0.038 to +0.065 | $+1168.52 | PASSES |
| Edge (model beats the ask by 3c+) | 3336 | 14.6% | 11.6% | +0.030 | +0.022 to +0.039 | $+1005.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0811 vs market 0.0891 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3962, bias $-0.01, sd $0.26 (set BASIS_SD near 0)
- spot at open: n=3961, bias $-4.05, sd $36.33 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4659 | 2351 | 55% | 57% |
| 60%-70% | 4170 | 2525 | 65% | 71% |
| 70%-80% | 3370 | 2262 | 75% | 82% |
| 80%-90% | 6672 | 2978 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3945 | 18702 | 0.1544 | 0.1583 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3993 (3945 with decision logging, v16+)
- Markets with a signal: 1265
- Alerts attempted: 600 · delivered: 592 · delivery failed: 8
- Simulated fills (quote available, size not verified): 154
- Expired alerts: 438 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 500 markets, would have won 342, +455.13 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 232 markets, would have won 184, +622.21 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 22 markets, would have won 15, +13.93 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 548/592 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4086 · valid comparisons: 3769
- Missing/untrusted: 77 sampling gaps (>6s hole or <20 samples), 208 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.27, typical gap $8.12, worst $359.05
- Coinbase would have named the wrong winner: 94/3769 (2.5%)
- Rounds settling within $10 of the target: 386, wrong winner 88 (23%)
- Rounds settling within $25 of the target: 963, wrong winner 94 (10%)
- Rounds settling within $50 of the target: 1713, wrong winner 94 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 591 (goal: 300)
- Simulated paper trades: 154 · no-trade (expired/unconfirmed): 437
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 64/154 = 42% vs break-even 44.9% (price paid + fee)
- Paper P&L after fees: -189.45 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 600
- Coinbase trade -> we received it: median 975 ms (worst 11434)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1604 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 268/591 | 323 | 0 | +257.75 |
| 10s | 248/591 | 343 | 0 | +196.20 |
| 20s | 211/591 | 380 | 0 | +11.98 |
| 30s | 154/591 | 437 | 0 | -189.45 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 372 · loops: 613707 · loops over 5s: 33 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

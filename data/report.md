# polybot report

Updated 2026-12-10 04:54 UTC | 19651 checkpoints logged | 18936 graded | 4004 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3956 settled rounds observed · 600 alerts (592 delivered) · **154 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 94/3780 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 317
2. **Model vs market accuracy (Brier, lower is better):** model 0.1546 vs market 0.1584 on 3956 rounds -> model sharper
3. **Simulated profit after fees:** -189.45 on 154 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.08 to +0.62
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 154 trades at the live 0.11 coefficient -202.70 · zero fee -105.66. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 268/592 · 10s 248/592 · 20s 211/592 · 30s 154/592
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 373 runs, stalls over 5s 33/615357 loops, longest BTC price gap 21.8s · checks with no market quote 606/19379 (book fallback used 7436) · bad close samples 77 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 154/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 154/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 358/591 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 154 tickets at every delay (right 64/154): 5s -228.51 · 10s -236.30 · 20s -223.62 · 30s -189.45. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 114, of which right 80/114. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3616 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3579 | 66.1% | 65.4% | +0.006 | -0.009 to +0.021 | $+217.06 | NO EDGE |
| Lean (bet the side BTC is on now) | 3582 | 67.8% | 67.6% | +0.002 | -0.013 to +0.017 | $+58.98 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1825 | 44.8% | 38.2% | +0.066 | +0.046 to +0.087 | $+1211.87 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 725 | 62.9% | 50.6% | +0.123 | +0.089 to +0.158 | $+893.96 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2045 vs market 0.2114 -> **model is sharper**

## 3:30 left (3828 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3780 | 66.3% | 64.4% | +0.019 | +0.005 to +0.033 | $+722.45 | PASSES |
| Lean (bet the side BTC is on now) | 3786 | 72.8% | 71.7% | +0.011 | -0.003 to +0.024 | $+399.89 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2201 | 37.9% | 32.9% | +0.050 | +0.032 to +0.067 | $+1091.38 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 425 | 62.6% | 51.3% | +0.112 | +0.068 to +0.157 | $+477.76 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1832 vs market 0.1874 -> **model is sharper**

## 3:00 left (3852 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3785 | 67.0% | 63.8% | +0.033 | +0.020 to +0.046 | $+1239.17 | PASSES |
| Lean (bet the side BTC is on now) | 3789 | 76.0% | 75.4% | +0.006 | -0.007 to +0.019 | $+231.89 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2443 | 31.7% | 28.1% | +0.036 | +0.021 to +0.052 | $+884.82 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 150 | 87.3% | 72.4% | +0.149 | +0.095 to +0.203 | $+223.75 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1648 vs market 0.1671 -> **model is sharper**

## 2:00 left (3849 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3554 | 61.5% | 59.2% | +0.023 | +0.011 to +0.035 | $+818.09 | PASSES |
| Lean (bet the side BTC is on now) | 3486 | 82.2% | 80.2% | +0.020 | +0.008 to +0.032 | $+697.43 | PASSES |
| Edge (model beats the ask by 3c+) | 2897 | 20.6% | 19.1% | +0.015 | +0.003 to +0.027 | $+426.96 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 97 | 90.7% | 73.0% | +0.177 | +0.119 to +0.236 | $+172.02 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1272 vs market 0.1263 -> **market is sharper**

## 1:00 left (3791 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2788 | 49.2% | 45.8% | +0.035 | +0.023 to +0.046 | $+962.92 | PASSES |
| Lean (bet the side BTC is on now) | 2279 | 86.5% | 81.3% | +0.052 | +0.038 to +0.066 | $+1181.53 | PASSES |
| Edge (model beats the ask by 3c+) | 3346 | 14.7% | 11.7% | +0.030 | +0.021 to +0.039 | $+1006.10 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0811 vs market 0.0890 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3973, bias $-0.01, sd $0.26 (set BASIS_SD near 0)
- spot at open: n=3972, bias $-4.04, sd $36.31 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4679 | 2361 | 55% | 57% |
| 60%-70% | 4183 | 2530 | 65% | 70% |
| 70%-80% | 3382 | 2269 | 75% | 82% |
| 80%-90% | 6681 | 2984 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3956 | 18756 | 0.1546 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4004 (3956 with decision logging, v16+)
- Markets with a signal: 1269
- Alerts attempted: 600 · delivered: 592 · delivery failed: 8
- Simulated fills (quote available, size not verified): 154
- Expired alerts: 438 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 503 markets, would have won 345, +471.44 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 233 markets, would have won 184, +618.40 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 22 markets, would have won 15, +13.93 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 548/592 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4097 · valid comparisons: 3780
- Missing/untrusted: 77 sampling gaps (>6s hole or <20 samples), 208 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.25, typical gap $8.11, worst $359.05
- Coinbase would have named the wrong winner: 94/3780 (2.5%)
- Rounds settling within $10 of the target: 387, wrong winner 88 (23%)
- Rounds settling within $25 of the target: 966, wrong winner 94 (10%)
- Rounds settling within $50 of the target: 1718, wrong winner 94 (5%)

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

- Runs: 373 · loops: 615357 · loops over 5s: 33 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

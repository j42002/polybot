# polybot report

Updated 2026-12-10 10:35 UTC | 19967 checkpoints logged | 19239 graded | 4068 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4020 settled rounds observed · 611 alerts (603 delivered) · **155 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 95/3841 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 322
2. **Model vs market accuracy (Brier, lower is better):** model 0.1543 vs market 0.1581 on 4020 rounds -> model sharper
3. **Simulated profit after fees:** -179.11 on 155 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.00 to +0.69
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 155 trades at the live 0.11 coefficient -192.44 · zero fee -94.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 270/603 · 10s 250/603 · 20s 213/603 · 30s 155/603
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 379 runs, stalls over 5s 33/625257 loops, longest BTC price gap 21.8s · checks with no market quote 614/19695 (book fallback used 7544) · bad close samples 79 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 155/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 155/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 369/602 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 155 tickets at every delay (right 65/155): 5s -218.17 · 10s -225.96 · 20s -213.28 · 30s -179.11. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 115, of which right 81/115. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3675 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3638 | 66.2% | 65.5% | +0.007 | -0.008 to +0.022 | $+265.63 | NO EDGE |
| Lean (bet the side BTC is on now) | 3641 | 67.9% | 67.7% | +0.003 | -0.012 to +0.018 | $+108.28 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1850 | 45.0% | 38.2% | +0.068 | +0.048 to +0.088 | $+1255.24 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 735 | 63.4% | 50.6% | +0.128 | +0.093 to +0.162 | $+938.50 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2111 -> **model is sharper**

## 3:30 left (3889 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3841 | 66.5% | 64.4% | +0.021 | +0.008 to +0.035 | $+814.95 | PASSES |
| Lean (bet the side BTC is on now) | 3847 | 72.9% | 71.8% | +0.011 | -0.003 to +0.025 | $+424.16 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2237 | 38.0% | 32.9% | +0.050 | +0.033 to +0.068 | $+1127.66 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 433 | 63.3% | 51.4% | +0.118 | +0.074 to +0.162 | $+512.54 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1828 vs market 0.1871 -> **model is sharper**

## 3:00 left (3913 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3846 | 67.0% | 63.6% | +0.034 | +0.021 to +0.046 | $+1289.00 | PASSES |
| Lean (bet the side BTC is on now) | 3850 | 76.1% | 75.4% | +0.007 | -0.006 to +0.020 | $+265.57 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2489 | 31.7% | 28.1% | +0.036 | +0.021 to +0.052 | $+906.84 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 152 | 87.5% | 72.4% | +0.151 | +0.097 to +0.204 | $+229.35 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1644 vs market 0.1668 -> **model is sharper**

## 2:00 left (3910 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3611 | 61.5% | 59.3% | +0.022 | +0.010 to +0.033 | $+786.85 | PASSES |
| Lean (bet the side BTC is on now) | 3543 | 82.2% | 80.2% | +0.020 | +0.008 to +0.032 | $+703.01 | PASSES |
| Edge (model beats the ask by 3c+) | 2946 | 20.4% | 19.1% | +0.013 | +0.001 to +0.024 | $+375.12 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 97 | 90.7% | 73.0% | +0.177 | +0.119 to +0.236 | $+172.02 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1272 vs market 0.1260 -> **market is sharper**

## 1:00 left (3852 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2836 | 49.3% | 45.9% | +0.035 | +0.023 to +0.046 | $+979.41 | PASSES |
| Lean (bet the side BTC is on now) | 2319 | 86.5% | 81.2% | +0.053 | +0.039 to +0.067 | $+1230.79 | PASSES |
| Edge (model beats the ask by 3c+) | 3399 | 14.7% | 11.7% | +0.030 | +0.021 to +0.038 | $+1014.66 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0808 vs market 0.0886 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4037, bias $-0.01, sd $0.26 (set BASIS_SD near 0)
- spot at open: n=4036, bias $-3.99, sd $36.14 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4743 | 2399 | 55% | 57% |
| 60%-70% | 4261 | 2575 | 65% | 71% |
| 70%-80% | 3448 | 2309 | 75% | 82% |
| 80%-90% | 6776 | 3027 | 87% | 97% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4020 | 19059 | 0.1543 | 0.1581 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4068 (4020 with decision logging, v16+)
- Markets with a signal: 1288
- Alerts attempted: 611 · delivered: 603 · delivery failed: 8
- Simulated fills (quote available, size not verified): 155
- Expired alerts: 448 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 508 markets, would have won 350, +489.48 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 236 markets, would have won 187, +633.90 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 23 markets, would have won 16, +16.83 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 557/603 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4163 · valid comparisons: 3841
- Missing/untrusted: 79 sampling gaps (>6s hole or <20 samples), 211 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.17, typical gap $8.08, worst $359.05
- Coinbase would have named the wrong winner: 95/3841 (2.5%)
- Rounds settling within $10 of the target: 397, wrong winner 89 (22%)
- Rounds settling within $25 of the target: 983, wrong winner 95 (10%)
- Rounds settling within $50 of the target: 1750, wrong winner 95 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 602 (goal: 300)
- Simulated paper trades: 155 · no-trade (expired/unconfirmed): 447
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 65/155 = 42% vs break-even 44.9% (price paid + fee)
- Paper P&L after fees: -179.11 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 611
- Coinbase trade -> we received it: median 975 ms (worst 11434)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1607 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 270/602 | 332 | 0 | +275.53 |
| 10s | 250/602 | 352 | 0 | +213.98 |
| 20s | 213/602 | 389 | 0 | +29.76 |
| 30s | 155/602 | 447 | 0 | -179.11 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 379 · loops: 625257 · loops over 5s: 33 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

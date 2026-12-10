# polybot report

Updated 2026-12-10 06:47 UTC | 19756 checkpoints logged | 19035 graded | 4024 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3976 settled rounds observed · 605 alerts (597 delivered) · **155 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 94/3799 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 320
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1582 on 3976 rounds -> model sharper
3. **Simulated profit after fees:** -179.11 on 155 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.00 to +0.69
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 155 trades at the live 0.11 coefficient -192.44 · zero fee -94.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 269/597 · 10s 249/597 · 20s 212/597 · 30s 155/597
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 375 runs, stalls over 5s 33/618657 loops, longest BTC price gap 21.8s · checks with no market quote 606/19484 (book fallback used 7474) · bad close samples 78 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 155/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 155/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 363/596 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 155 tickets at every delay (right 65/155): 5s -218.17 · 10s -225.96 · 20s -213.28 · 30s -179.11. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 114, of which right 80/114. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3635 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3598 | 66.1% | 65.4% | +0.006 | -0.009 to +0.021 | $+225.90 | NO EDGE |
| Lean (bet the side BTC is on now) | 3601 | 67.8% | 67.6% | +0.002 | -0.013 to +0.017 | $+74.84 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1834 | 44.8% | 38.2% | +0.066 | +0.046 to +0.087 | $+1215.09 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 728 | 63.0% | 50.6% | +0.125 | +0.090 to +0.160 | $+909.77 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2044 vs market 0.2111 -> **model is sharper**

## 3:30 left (3848 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3800 | 66.3% | 64.4% | +0.019 | +0.006 to +0.033 | $+739.58 | PASSES |
| Lean (bet the side BTC is on now) | 3806 | 72.9% | 71.7% | +0.011 | -0.002 to +0.025 | $+428.55 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2214 | 37.9% | 32.9% | +0.050 | +0.033 to +0.068 | $+1107.36 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 429 | 62.9% | 51.5% | +0.115 | +0.071 to +0.159 | $+492.68 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1830 vs market 0.1873 -> **model is sharper**

## 3:00 left (3872 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3805 | 67.0% | 63.7% | +0.033 | +0.020 to +0.046 | $+1259.60 | PASSES |
| Lean (bet the side BTC is on now) | 3809 | 76.1% | 75.4% | +0.007 | -0.006 to +0.020 | $+268.76 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2462 | 31.8% | 28.1% | +0.037 | +0.021 to +0.052 | $+903.72 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 151 | 87.4% | 72.4% | +0.150 | +0.096 to +0.204 | $+226.74 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1645 vs market 0.1669 -> **model is sharper**

## 2:00 left (3869 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3571 | 61.5% | 59.3% | +0.022 | +0.011 to +0.034 | $+801.46 | PASSES |
| Lean (bet the side BTC is on now) | 3503 | 82.3% | 80.2% | +0.021 | +0.009 to +0.032 | $+719.13 | PASSES |
| Edge (model beats the ask by 3c+) | 2913 | 20.5% | 19.1% | +0.014 | +0.002 to +0.026 | $+414.05 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 97 | 90.7% | 73.0% | +0.177 | +0.119 to +0.236 | $+172.02 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1270 vs market 0.1260 -> **market is sharper**

## 1:00 left (3811 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2806 | 49.2% | 45.8% | +0.034 | +0.023 to +0.045 | $+955.43 | PASSES |
| Lean (bet the side BTC is on now) | 2293 | 86.4% | 81.3% | +0.052 | +0.038 to +0.065 | $+1184.80 | PASSES |
| Edge (model beats the ask by 3c+) | 3362 | 14.6% | 11.7% | +0.030 | +0.021 to +0.038 | $+1000.29 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0811 vs market 0.0888 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3993, bias $-0.01, sd $0.26 (set BASIS_SD near 0)
- spot at open: n=3992, bias $-4.05, sd $36.25 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4707 | 2376 | 55% | 57% |
| 60%-70% | 4203 | 2543 | 65% | 71% |
| 70%-80% | 3403 | 2282 | 75% | 82% |
| 80%-90% | 6711 | 2998 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3976 | 18855 | 0.1544 | 0.1582 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4024 (3976 with decision logging, v16+)
- Markets with a signal: 1277
- Alerts attempted: 605 · delivered: 597 · delivery failed: 8
- Simulated fills (quote available, size not verified): 155
- Expired alerts: 442 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 504 markets, would have won 346, +474.43 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 234 markets, would have won 185, +622.66 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 23 markets, would have won 16, +16.83 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 553/597 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4119 · valid comparisons: 3799
- Missing/untrusted: 78 sampling gaps (>6s hole or <20 samples), 210 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.22, typical gap $8.10, worst $359.05
- Coinbase would have named the wrong winner: 94/3799 (2.5%)
- Rounds settling within $10 of the target: 391, wrong winner 88 (23%)
- Rounds settling within $25 of the target: 974, wrong winner 94 (10%)
- Rounds settling within $50 of the target: 1729, wrong winner 94 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 596 (goal: 300)
- Simulated paper trades: 155 · no-trade (expired/unconfirmed): 441
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 65/155 = 42% vs break-even 44.9% (price paid + fee)
- Paper P&L after fees: -179.11 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 605
- Coinbase trade -> we received it: median 975 ms (worst 11434)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1604 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 269/596 | 327 | 0 | +268.09 |
| 10s | 249/596 | 347 | 0 | +206.54 |
| 20s | 212/596 | 384 | 0 | +22.32 |
| 30s | 155/596 | 441 | 0 | -179.11 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 375 · loops: 618657 · loops over 5s: 33 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

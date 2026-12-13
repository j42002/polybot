# polybot report

Updated 2026-12-13 22:04 UTC | 24397 checkpoints logged | 23113 graded | 4954 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4906 settled rounds observed · 722 alerts (708 delivered) · **188 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 114/4692 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 439
2. **Model vs market accuracy (Brier, lower is better):** model 0.1549 vs market 0.1590 on 4906 rounds -> model sharper
3. **Simulated profit after fees:** -83.81 on 188 trades of $10 · win rate 45% vs break-even 45%, 95% range per trade -2.13 to +1.24
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 188 trades at the live 0.11 coefficient -99.92 · zero fee +18.10. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 336/708 · 10s 310/708 · 20s 265/708 · 30s 188/708
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 467 runs, stalls over 5s 47/770419 loops, longest BTC price gap 21.8s · checks with no market quote 1171/24125 (book fallback used 8986) · bad close samples 98 · undelivered alerts 14 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 188/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 188/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 433/707 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 188 tickets at every delay (right 85/188): 5s -140.15 · 10s -146.28 · 20s -139.73 · 30s -83.81. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 148, of which right 99/148. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4373 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4333 | 65.6% | 65.4% | +0.002 | -0.012 to +0.015 | $+75.59 | NO EDGE |
| Lean (bet the side BTC is on now) | 4336 | 67.6% | 67.7% | -0.001 | -0.015 to +0.013 | $-48.17 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2174 | 45.1% | 38.2% | +0.069 | +0.050 to +0.088 | $+1500.58 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 852 | 63.4% | 50.5% | +0.128 | +0.097 to +0.160 | $+1093.31 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2050 vs market 0.2115 -> **model is sharper**

## 3:30 left (4631 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4579 | 66.2% | 64.3% | +0.019 | +0.007 to +0.032 | $+875.89 | PASSES |
| Lean (bet the side BTC is on now) | 4585 | 72.4% | 71.8% | +0.007 | -0.006 to +0.019 | $+302.44 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2640 | 38.2% | 33.0% | +0.052 | +0.036 to +0.068 | $+1371.49 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 514 | 62.8% | 51.6% | +0.113 | +0.072 to +0.153 | $+579.08 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1888 -> **model is sharper**

## 3:00 left (4683 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4606 | 66.3% | 63.4% | +0.029 | +0.017 to +0.041 | $+1327.40 | PASSES |
| Lean (bet the side BTC is on now) | 4613 | 75.5% | 75.1% | +0.004 | -0.008 to +0.016 | $+194.39 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2955 | 32.7% | 28.3% | +0.044 | +0.030 to +0.058 | $+1305.24 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 176 | 84.1% | 72.0% | +0.121 | +0.067 to +0.176 | $+213.33 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1663 vs market 0.1697 -> **model is sharper**

## 2:00 left (4733 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4401 | 61.7% | 59.4% | +0.023 | +0.013 to +0.034 | $+1019.19 | PASSES |
| Lean (bet the side BTC is on now) | 4325 | 82.6% | 80.1% | +0.025 | +0.014 to +0.035 | $+1065.62 | PASSES |
| Edge (model beats the ask by 3c+) | 3536 | 21.2% | 19.6% | +0.017 | +0.006 to +0.027 | $+583.69 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 124 | 91.9% | 73.1% | +0.189 | +0.140 to +0.237 | $+234.16 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1276 vs market 0.1272 -> **market is sharper**

## 1:00 left (4693 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3487 | 49.5% | 46.5% | +0.030 | +0.020 to +0.040 | $+1041.98 | PASSES |
| Lean (bet the side BTC is on now) | 2882 | 86.8% | 81.6% | +0.052 | +0.040 to +0.065 | $+1511.56 | PASSES |
| Edge (model beats the ask by 3c+) | 4127 | 14.6% | 11.8% | +0.029 | +0.021 to +0.037 | $+1188.91 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0814 vs market 0.0886 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4920, bias $-0.01, sd $0.23 (set BASIS_SD near 0)
- spot at open: n=4919, bias $-3.11, sd $33.67 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5689 | 2899 | 55% | 57% |
| 60%-70% | 5170 | 3124 | 65% | 70% |
| 70%-80% | 4142 | 2787 | 75% | 83% |
| 80%-90% | 8101 | 3694 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4906 | 22933 | 0.1549 | 0.159 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4954 (4906 with decision logging, v16+)
- Markets with a signal: 1513
- Alerts attempted: 722 · delivered: 708 · delivery failed: 14
- Simulated fills (quote available, size not verified): 188
- Expired alerts: 520 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 600 markets, would have won 408, +527.61 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 269 markets, would have won 215, +734.24 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 28 markets, would have won 20, +27.53 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 657/708 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5131 · valid comparisons: 4692
- Missing/untrusted: 98 sampling gaps (>6s hole or <20 samples), 303 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.10, typical gap $7.76, worst $359.05
- Coinbase would have named the wrong winner: 114/4692 (2.4%)
- Rounds settling within $10 of the target: 526, wrong winner 108 (21%)
- Rounds settling within $25 of the target: 1307, wrong winner 114 (9%)
- Rounds settling within $50 of the target: 2301, wrong winner 114 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 707 (goal: 300)
- Simulated paper trades: 188 · no-trade (expired/unconfirmed): 519
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 85/188 = 45% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -83.81 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 722
- Coinbase trade -> we received it: median 988 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 72 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 336/707 | 371 | 0 | +413.58 |
| 10s | 310/707 | 397 | 0 | +393.05 |
| 20s | 265/707 | 442 | 0 | +173.82 |
| 30s | 188/707 | 519 | 0 | -83.81 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 467 · loops: 770419 · loops over 5s: 47 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

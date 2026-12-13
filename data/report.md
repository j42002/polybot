# polybot report

Updated 2026-12-13 17:19 UTC | 24138 checkpoints logged | 22884 graded | 4904 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4856 settled rounds observed · 714 alerts (700 delivered) · **185 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 114/4644 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 432
2. **Model vs market accuracy (Brier, lower is better):** model 0.1547 vs market 0.1586 on 4856 rounds -> model sharper
3. **Simulated profit after fees:** -96.22 on 185 trades of $10 · win rate 45% vs break-even 45%, 95% range per trade -2.22 to +1.18
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 185 trades at the live 0.11 coefficient -112.05 · zero fee +3.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 329/700 · 10s 304/700 · 20s 259/700 · 30s 185/700
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 462 runs, stalls over 5s 47/762169 loops, longest BTC price gap 21.8s · checks with no market quote 1142/23866 (book fallback used 8881) · bad close samples 97 · undelivered alerts 14 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 185/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 185/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 428/699 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 185 tickets at every delay (right 83/185): 5s -152.76 · 10s -158.89 · 20s -152.34 · 30s -96.22. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 144, of which right 96/144. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4328 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4288 | 65.6% | 65.5% | +0.002 | -0.012 to +0.016 | $+78.72 | NO EDGE |
| Lean (bet the side BTC is on now) | 4291 | 67.6% | 67.7% | -0.001 | -0.014 to +0.013 | $-23.08 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2155 | 45.2% | 38.2% | +0.071 | +0.052 to +0.089 | $+1522.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 845 | 63.6% | 50.6% | +0.130 | +0.098 to +0.162 | $+1097.85 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2048 vs market 0.2116 -> **model is sharper**

## 3:30 left (4585 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4533 | 66.2% | 64.3% | +0.019 | +0.007 to +0.032 | $+865.47 | PASSES |
| Lean (bet the side BTC is on now) | 4539 | 72.4% | 71.8% | +0.007 | -0.006 to +0.019 | $+306.96 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2613 | 38.3% | 33.0% | +0.052 | +0.036 to +0.068 | $+1366.02 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 508 | 63.0% | 51.6% | +0.114 | +0.073 to +0.154 | $+577.25 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1886 -> **model is sharper**

## 3:00 left (4638 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4562 | 66.4% | 63.4% | +0.029 | +0.017 to +0.041 | $+1336.22 | PASSES |
| Lean (bet the side BTC is on now) | 4568 | 75.5% | 75.1% | +0.004 | -0.008 to +0.016 | $+182.96 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2929 | 32.6% | 28.3% | +0.043 | +0.029 to +0.057 | $+1262.33 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 175 | 84.6% | 72.0% | +0.126 | +0.072 to +0.180 | $+220.34 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1692 -> **model is sharper**

## 2:00 left (4687 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4356 | 61.7% | 59.4% | +0.023 | +0.012 to +0.034 | $+1001.09 | PASSES |
| Lean (bet the side BTC is on now) | 4280 | 82.6% | 80.1% | +0.025 | +0.014 to +0.035 | $+1057.69 | PASSES |
| Edge (model beats the ask by 3c+) | 3504 | 21.2% | 19.6% | +0.016 | +0.005 to +0.027 | $+561.19 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 124 | 91.9% | 73.1% | +0.189 | +0.140 to +0.237 | $+234.16 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1273 vs market 0.1269 -> **market is sharper**

## 1:00 left (4646 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3450 | 49.6% | 46.6% | +0.031 | +0.020 to +0.041 | $+1054.37 | PASSES |
| Lean (bet the side BTC is on now) | 2851 | 87.0% | 81.6% | +0.053 | +0.041 to +0.065 | $+1519.80 | PASSES |
| Edge (model beats the ask by 3c+) | 4088 | 14.6% | 11.8% | +0.028 | +0.020 to +0.036 | $+1148.33 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0809 vs market 0.0876 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4870, bias $-0.01, sd $0.24 (set BASIS_SD near 0)
- spot at open: n=4869, bias $-3.14, sd $33.81 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5629 | 2868 | 55% | 57% |
| 60%-70% | 5107 | 3089 | 65% | 70% |
| 70%-80% | 4099 | 2760 | 75% | 83% |
| 80%-90% | 8038 | 3664 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4856 | 22704 | 0.1547 | 0.1586 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4904 (4856 with decision logging, v16+)
- Markets with a signal: 1500
- Alerts attempted: 714 · delivered: 700 · delivery failed: 14
- Simulated fills (quote available, size not verified): 185
- Expired alerts: 515 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 596 markets, would have won 407, +541.61 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 267 markets, would have won 215, +743.61 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 28 markets, would have won 20, +27.53 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 651/700 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5076 · valid comparisons: 4644
- Missing/untrusted: 97 sampling gaps (>6s hole or <20 samples), 297 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.13, typical gap $7.78, worst $359.05
- Coinbase would have named the wrong winner: 114/4644 (2.5%)
- Rounds settling within $10 of the target: 515, wrong winner 108 (21%)
- Rounds settling within $25 of the target: 1280, wrong winner 114 (9%)
- Rounds settling within $50 of the target: 2261, wrong winner 114 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 699 (goal: 300)
- Simulated paper trades: 185 · no-trade (expired/unconfirmed): 514
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 83/185 = 45% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -96.22 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 714
- Coinbase trade -> we received it: median 987 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 72 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 329/699 | 370 | 0 | +372.92 |
| 10s | 304/699 | 395 | 0 | +365.10 |
| 20s | 259/699 | 440 | 0 | +145.87 |
| 30s | 185/699 | 514 | 0 | -96.22 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 462 · loops: 762169 · loops over 5s: 47 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

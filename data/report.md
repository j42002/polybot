# polybot report

Updated 2026-12-05 19:36 UTC | 13857 checkpoints logged | 13349 graded | 2825 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2777 settled rounds observed · 432 alerts (425 delivered) · **119 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 82/2682 valid rounds (3.1%) where Coinbase points at the wrong winner · missing 195
2. **Model vs market accuracy (Brier, lower is better):** model 0.1558 vs market 0.1587 on 2777 rounds -> model sharper
3. **Simulated profit after fees:** -178.34 on 119 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.56 to +0.56
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 119 trades at the live 0.11 coefficient -188.51 · zero fee -114.01. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 202/425 · 10s 190/425 · 20s 163/425 · 30s 119/425
5. **Max drawdown:** -226.47
6. **Loop health and missing data:** 262 runs, stalls over 5s 21/432230 loops, longest BTC price gap 21.8s · checks with no market quote 412/13585 (book fallback used 5446) · bad close samples 55 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 119/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 119/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 254/425 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 119 tickets at every delay (right 49/119): 5s -189.96 · 10s -195.16 · 20s -184.78 · 30s -178.34. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 83, of which right 57/83. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2547 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2535 | 66.9% | 65.4% | +0.016 | -0.002 to +0.034 | $+398.78 | NO EDGE |
| Lean (bet the side BTC is on now) | 2538 | 68.0% | 67.6% | +0.004 | -0.014 to +0.022 | $+109.06 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1318 | 45.7% | 39.1% | +0.066 | +0.042 to +0.090 | $+871.90 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 552 | 62.5% | 50.8% | +0.117 | +0.077 to +0.157 | $+645.93 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2103 -> **model is sharper**

## 3:30 left (2696 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2675 | 65.7% | 64.3% | +0.014 | -0.003 to +0.030 | $+370.43 | NO EDGE |
| Lean (bet the side BTC is on now) | 2681 | 72.5% | 71.6% | +0.009 | -0.007 to +0.025 | $+244.88 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1574 | 37.4% | 33.4% | +0.040 | +0.019 to +0.061 | $+634.84 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 305 | 60.3% | 51.0% | +0.093 | +0.040 to +0.147 | $+284.32 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1850 vs market 0.1879 -> **model is sharper**

## 3:00 left (2717 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2684 | 67.3% | 63.9% | +0.034 | +0.019 to +0.050 | $+920.31 | PASSES |
| Lean (bet the side BTC is on now) | 2687 | 75.9% | 75.2% | +0.007 | -0.008 to +0.022 | $+188.97 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1741 | 32.1% | 28.8% | +0.033 | +0.014 to +0.051 | $+572.62 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 121 | 86.8% | 72.0% | +0.147 | +0.086 to +0.209 | $+178.41 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1650 vs market 0.1670 -> **model is sharper**

## 2:00 left (2714 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2518 | 61.0% | 59.6% | +0.014 | +0.000 to +0.028 | $+359.55 | PASSES |
| Lean (bet the side BTC is on now) | 2471 | 81.7% | 80.3% | +0.014 | -0.001 to +0.028 | $+342.13 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2056 | 20.9% | 19.7% | +0.013 | -0.002 to +0.027 | $+258.40 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 77 | 88.3% | 72.4% | +0.159 | +0.086 to +0.232 | $+122.27 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1295 vs market 0.1282 -> **market is sharper**

## 1:00 left (2675 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1964 | 49.3% | 46.2% | +0.031 | +0.017 to +0.045 | $+608.42 | PASSES |
| Lean (bet the side BTC is on now) | 1617 | 86.0% | 81.5% | +0.045 | +0.028 to +0.061 | $+724.77 | PASSES |
| Edge (model beats the ask by 3c+) | 2376 | 14.6% | 11.7% | +0.028 | +0.018 to +0.038 | $+669.72 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0844 vs market 0.0895 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2820, bias $-0.01, sd $0.31 (set BASIS_SD near 0)
- spot at open: n=2819, bias $-5.07, sd $39.37 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3232 | 1644 | 55% | 57% |
| 60%-70% | 2949 | 1778 | 65% | 71% |
| 70%-80% | 2417 | 1607 | 75% | 81% |
| 80%-90% | 4740 | 2105 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2777 | 13169 | 0.1558 | 0.1587 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2825 (2777 with decision logging, v16+)
- Markets with a signal: 951
- Alerts attempted: 432 · delivered: 425 · delivery failed: 7
- Simulated fills (quote available, size not verified): 119
- Expired alerts: 306 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 377 markets, would have won 252, +270.98 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 193 markets, would have won 150, +494.36 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 387/425 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2877 · valid comparisons: 2682
- Missing/untrusted: 55 sampling gaps (>6s hole or <20 samples), 132 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.60, typical gap $8.97, worst $359.05
- Coinbase would have named the wrong winner: 82/2682 (3.1%)
- Rounds settling within $10 of the target: 299, wrong winner 76 (25%)
- Rounds settling within $25 of the target: 742, wrong winner 82 (11%)
- Rounds settling within $50 of the target: 1297, wrong winner 82 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 425 (goal: 300)
- Simulated paper trades: 119 · no-trade (expired/unconfirmed): 306
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 49/119 = 41% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -178.34 at $10 a trade · max drawdown: -226.47

## Ticket speed (measured, not assumed)

- Tickets: 432
- Coinbase trade -> we received it: median 990 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1576 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 202/425 | 223 | 0 | +128.50 |
| 10s | 190/425 | 235 | 0 | +96.76 |
| 20s | 163/425 | 262 | 0 | -4.08 |
| 30s | 119/425 | 306 | 0 | -178.34 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 262 · loops: 432230 · loops over 5s: 21 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

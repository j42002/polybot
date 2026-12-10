# polybot report

Updated 2026-12-10 17:13 UTC | 20221 checkpoints logged | 19468 graded | 4119 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4071 settled rounds observed · 620 alerts (612 delivered) · **157 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 96/3890 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 350
2. **Model vs market accuracy (Brier, lower is better):** model 0.1542 vs market 0.1580 on 4071 rounds -> model sharper
3. **Simulated profit after fees:** -177.44 on 157 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.96 to +0.70
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 157 trades at the live 0.11 coefficient -190.95 · zero fee -92.10. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 273/612 · 10s 253/612 · 20s 216/612 · 30s 157/612
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 386 runs, stalls over 5s 33/636807 loops, longest BTC price gap 21.8s · checks with no market quote 641/19949 (book fallback used 7614) · bad close samples 80 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 157/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 157/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 374/611 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 157 tickets at every delay (right 66/157): 5s -216.50 · 10s -224.29 · 20s -211.61 · 30s -177.44. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 116, of which right 81/116. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3719 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3682 | 66.2% | 65.4% | +0.008 | -0.007 to +0.023 | $+295.11 | NO EDGE |
| Lean (bet the side BTC is on now) | 3685 | 68.0% | 67.6% | +0.004 | -0.011 to +0.019 | $+145.89 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1874 | 44.7% | 38.1% | +0.066 | +0.046 to +0.086 | $+1231.56 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 745 | 63.1% | 50.6% | +0.125 | +0.091 to +0.159 | $+934.02 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2107 -> **model is sharper**

## 3:30 left (3933 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3885 | 66.5% | 64.4% | +0.021 | +0.008 to +0.035 | $+818.34 | PASSES |
| Lean (bet the side BTC is on now) | 3891 | 72.9% | 71.7% | +0.011 | -0.002 to +0.025 | $+443.89 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2263 | 38.0% | 32.9% | +0.051 | +0.033 to +0.068 | $+1146.60 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 436 | 63.3% | 51.4% | +0.119 | +0.075 to +0.163 | $+517.84 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1827 vs market 0.1871 -> **model is sharper**

## 3:00 left (3957 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3890 | 67.0% | 63.6% | +0.033 | +0.021 to +0.046 | $+1302.12 | PASSES |
| Lean (bet the side BTC is on now) | 3894 | 76.1% | 75.3% | +0.008 | -0.005 to +0.020 | $+299.23 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2518 | 31.9% | 28.1% | +0.038 | +0.023 to +0.053 | $+957.26 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 154 | 87.7% | 72.4% | +0.153 | +0.100 to +0.206 | $+235.63 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1642 vs market 0.1668 -> **model is sharper**

## 2:00 left (3958 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3656 | 61.5% | 59.3% | +0.022 | +0.011 to +0.034 | $+812.23 | PASSES |
| Lean (bet the side BTC is on now) | 3588 | 82.3% | 80.2% | +0.020 | +0.009 to +0.032 | $+732.69 | PASSES |
| Edge (model beats the ask by 3c+) | 2980 | 20.4% | 19.1% | +0.013 | +0.001 to +0.025 | $+384.88 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 97 | 90.7% | 73.0% | +0.177 | +0.119 to +0.236 | $+172.02 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1271 vs market 0.1260 -> **market is sharper**

## 1:00 left (3901 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2871 | 49.2% | 45.8% | +0.034 | +0.023 to +0.045 | $+975.50 | PASSES |
| Lean (bet the side BTC is on now) | 2350 | 86.6% | 81.2% | +0.053 | +0.040 to +0.067 | $+1256.97 | PASSES |
| Edge (model beats the ask by 3c+) | 3444 | 14.7% | 11.7% | +0.029 | +0.021 to +0.038 | $+1010.56 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0809 vs market 0.0886 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4088, bias $-0.01, sd $0.26 (set BASIS_SD near 0)
- spot at open: n=4087, bias $-4.01, sd $36.06 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4802 | 2431 | 55% | 57% |
| 60%-70% | 4323 | 2611 | 65% | 71% |
| 70%-80% | 3487 | 2338 | 75% | 83% |
| 80%-90% | 6845 | 3062 | 87% | 97% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4071 | 19288 | 0.1542 | 0.158 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4119 (4071 with decision logging, v16+)
- Markets with a signal: 1303
- Alerts attempted: 620 · delivered: 612 · delivery failed: 8
- Simulated fills (quote available, size not verified): 157
- Expired alerts: 455 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 513 markets, would have won 352, +483.77 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 237 markets, would have won 188, +637.38 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 23 markets, would have won 16, +16.83 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 565/612 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4240 · valid comparisons: 3890
- Missing/untrusted: 80 sampling gaps (>6s hole or <20 samples), 238 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.11, typical gap $8.06, worst $359.05
- Coinbase would have named the wrong winner: 96/3890 (2.5%)
- Rounds settling within $10 of the target: 403, wrong winner 90 (22%)
- Rounds settling within $25 of the target: 992, wrong winner 96 (10%)
- Rounds settling within $50 of the target: 1767, wrong winner 96 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 611 (goal: 300)
- Simulated paper trades: 157 · no-trade (expired/unconfirmed): 454
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 66/157 = 42% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -177.44 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 620
- Coinbase trade -> we received it: median 979 ms (worst 11434)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1608 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 273/611 | 338 | 0 | +266.60 |
| 10s | 253/611 | 358 | 0 | +205.05 |
| 20s | 216/611 | 395 | 0 | +20.83 |
| 30s | 157/611 | 454 | 0 | -177.44 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 386 · loops: 636807 · loops over 5s: 33 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

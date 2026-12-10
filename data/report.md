# polybot report

Updated 2026-12-10 21:58 UTC | 20481 checkpoints logged | 19686 graded | 4172 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4124 settled rounds observed · 626 alerts (618 delivered) · **158 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 96/3940 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 355
2. **Model vs market accuracy (Brier, lower is better):** model 0.1539 vs market 0.1578 on 4124 rounds -> model sharper
3. **Simulated profit after fees:** -169.02 on 158 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.90 to +0.76
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 158 trades at the live 0.11 coefficient -182.60 · zero fee -83.23. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 274/618 · 10s 254/618 · 20s 217/618 · 30s 158/618
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 391 runs, stalls over 5s 33/645057 loops, longest BTC price gap 21.8s · checks with no market quote 685/20209 (book fallback used 7689) · bad close samples 82 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 158/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 158/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 379/617 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 158 tickets at every delay (right 67/158): 5s -208.08 · 10s -215.87 · 20s -203.19 · 30s -169.02. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 116, of which right 81/116. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3759 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3722 | 66.2% | 65.4% | +0.008 | -0.007 to +0.023 | $+295.66 | NO EDGE |
| Lean (bet the side BTC is on now) | 3725 | 68.0% | 67.6% | +0.004 | -0.011 to +0.019 | $+146.95 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1893 | 45.0% | 38.2% | +0.068 | +0.048 to +0.088 | $+1282.49 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 754 | 63.4% | 50.6% | +0.128 | +0.094 to +0.162 | $+964.73 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2110 -> **model is sharper**

## 3:30 left (3974 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3926 | 66.6% | 64.4% | +0.022 | +0.009 to +0.036 | $+882.91 | PASSES |
| Lean (bet the side BTC is on now) | 3932 | 73.0% | 71.7% | +0.012 | -0.001 to +0.026 | $+484.89 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2279 | 38.0% | 32.9% | +0.050 | +0.033 to +0.068 | $+1150.46 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 442 | 63.1% | 51.4% | +0.118 | +0.074 to +0.161 | $+519.98 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1825 vs market 0.1868 -> **model is sharper**

## 3:00 left (3998 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3931 | 67.0% | 63.7% | +0.034 | +0.021 to +0.046 | $+1323.42 | PASSES |
| Lean (bet the side BTC is on now) | 3935 | 76.2% | 75.4% | +0.009 | -0.004 to +0.021 | $+337.38 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2539 | 31.9% | 28.2% | +0.038 | +0.023 to +0.053 | $+961.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 154 | 87.7% | 72.4% | +0.153 | +0.100 to +0.206 | $+235.63 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1639 vs market 0.1665 -> **model is sharper**

## 2:00 left (4004 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3701 | 61.5% | 59.3% | +0.022 | +0.010 to +0.033 | $+808.22 | PASSES |
| Lean (bet the side BTC is on now) | 3633 | 82.4% | 80.3% | +0.021 | +0.009 to +0.032 | $+750.60 | PASSES |
| Edge (model beats the ask by 3c+) | 3013 | 20.3% | 19.1% | +0.013 | +0.001 to +0.024 | $+378.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 99 | 89.9% | 73.0% | +0.169 | +0.109 to +0.229 | $+167.71 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1269 vs market 0.1258 -> **market is sharper**

## 1:00 left (3951 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2904 | 49.2% | 45.8% | +0.034 | +0.023 to +0.045 | $+984.71 | PASSES |
| Lean (bet the side BTC is on now) | 2376 | 86.6% | 81.2% | +0.054 | +0.041 to +0.067 | $+1283.62 | PASSES |
| Edge (model beats the ask by 3c+) | 3489 | 14.6% | 11.7% | +0.029 | +0.021 to +0.037 | $+1009.18 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0806 vs market 0.0881 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4141, bias $-0.01, sd $0.26 (set BASIS_SD near 0)
- spot at open: n=4140, bias $-3.95, sd $35.89 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4847 | 2457 | 55% | 57% |
| 60%-70% | 4364 | 2640 | 65% | 71% |
| 70%-80% | 3525 | 2366 | 75% | 83% |
| 80%-90% | 6939 | 3106 | 87% | 97% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4124 | 19506 | 0.1539 | 0.1578 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4172 (4124 with decision logging, v16+)
- Markets with a signal: 1318
- Alerts attempted: 626 · delivered: 618 · delivery failed: 8
- Simulated fills (quote available, size not verified): 158
- Expired alerts: 460 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 519 markets, would have won 354, +471.28 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 240 markets, would have won 191, +650.78 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 24 markets, would have won 17, +21.89 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 571/618 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4295 · valid comparisons: 3940
- Missing/untrusted: 82 sampling gaps (>6s hole or <20 samples), 241 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.06, typical gap $8.02, worst $359.05
- Coinbase would have named the wrong winner: 96/3940 (2.4%)
- Rounds settling within $10 of the target: 408, wrong winner 90 (22%)
- Rounds settling within $25 of the target: 1004, wrong winner 96 (10%)
- Rounds settling within $50 of the target: 1787, wrong winner 96 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 617 (goal: 300)
- Simulated paper trades: 158 · no-trade (expired/unconfirmed): 459
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 67/158 = 42% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -169.02 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 626
- Coinbase trade -> we received it: median 979 ms (worst 11434)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1610 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 274/617 | 343 | 0 | +275.02 |
| 10s | 254/617 | 363 | 0 | +213.47 |
| 20s | 217/617 | 400 | 0 | +29.25 |
| 30s | 158/617 | 459 | 0 | -169.02 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 391 · loops: 645057 · loops over 5s: 33 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

# polybot report

Updated 2026-12-10 21:01 UTC | 20429 checkpoints logged | 19643 graded | 4162 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4114 settled rounds observed · 626 alerts (618 delivered) · **158 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 96/3930 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 354
2. **Model vs market accuracy (Brier, lower is better):** model 0.1540 vs market 0.1578 on 4114 rounds -> model sharper
3. **Simulated profit after fees:** -169.02 on 158 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.90 to +0.76
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 158 trades at the live 0.11 coefficient -182.60 · zero fee -83.23. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 274/618 · 10s 254/618 · 20s 217/618 · 30s 158/618
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 390 runs, stalls over 5s 33/643407 loops, longest BTC price gap 21.8s · checks with no market quote 672/20157 (book fallback used 7674) · bad close samples 82 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 158/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 158/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 378/616 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 158 tickets at every delay (right 67/158): 5s -208.08 · 10s -215.87 · 20s -203.19 · 30s -169.02. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 116, of which right 81/116. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3752 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3715 | 66.2% | 65.4% | +0.008 | -0.007 to +0.023 | $+298.77 | NO EDGE |
| Lean (bet the side BTC is on now) | 3718 | 68.0% | 67.6% | +0.004 | -0.011 to +0.019 | $+152.06 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1890 | 44.9% | 38.2% | +0.067 | +0.047 to +0.087 | $+1273.74 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 752 | 63.3% | 50.6% | +0.127 | +0.093 to +0.161 | $+955.01 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2108 -> **model is sharper**

## 3:30 left (3966 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3918 | 66.6% | 64.4% | +0.022 | +0.009 to +0.036 | $+864.41 | PASSES |
| Lean (bet the side BTC is on now) | 3924 | 72.9% | 71.7% | +0.012 | -0.001 to +0.026 | $+474.78 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2273 | 38.0% | 32.9% | +0.051 | +0.033 to +0.068 | $+1148.85 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 440 | 63.2% | 51.4% | +0.118 | +0.075 to +0.162 | $+520.32 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1826 vs market 0.1869 -> **model is sharper**

## 3:00 left (3990 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3923 | 67.0% | 63.7% | +0.033 | +0.021 to +0.046 | $+1308.71 | PASSES |
| Lean (bet the side BTC is on now) | 3927 | 76.2% | 75.4% | +0.008 | -0.004 to +0.021 | $+327.56 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2535 | 32.0% | 28.2% | +0.038 | +0.023 to +0.053 | $+962.81 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 154 | 87.7% | 72.4% | +0.153 | +0.100 to +0.206 | $+235.63 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1639 vs market 0.1666 -> **model is sharper**

## 2:00 left (3994 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3692 | 61.5% | 59.3% | +0.022 | +0.010 to +0.033 | $+805.68 | PASSES |
| Lean (bet the side BTC is on now) | 3624 | 82.3% | 80.3% | +0.021 | +0.009 to +0.032 | $+745.54 | PASSES |
| Edge (model beats the ask by 3c+) | 3007 | 20.4% | 19.1% | +0.013 | +0.001 to +0.025 | $+389.87 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 98 | 90.8% | 73.0% | +0.178 | +0.121 to +0.236 | $+174.91 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1270 vs market 0.1259 -> **market is sharper**

## 1:00 left (3941 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2900 | 49.2% | 45.8% | +0.034 | +0.023 to +0.045 | $+981.16 | PASSES |
| Lean (bet the side BTC is on now) | 2373 | 86.6% | 81.2% | +0.054 | +0.040 to +0.067 | $+1278.06 | PASSES |
| Edge (model beats the ask by 3c+) | 3480 | 14.6% | 11.7% | +0.029 | +0.021 to +0.037 | $+1005.71 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0807 vs market 0.0881 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4131, bias $-0.01, sd $0.26 (set BASIS_SD near 0)
- spot at open: n=4130, bias $-3.97, sd $35.91 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4838 | 2451 | 55% | 57% |
| 60%-70% | 4356 | 2635 | 65% | 71% |
| 70%-80% | 3518 | 2360 | 75% | 83% |
| 80%-90% | 6920 | 3097 | 87% | 97% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4114 | 19463 | 0.154 | 0.1578 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4162 (4114 with decision logging, v16+)
- Markets with a signal: 1314
- Alerts attempted: 626 · delivered: 618 · delivery failed: 8
- Simulated fills (quote available, size not verified): 158
- Expired alerts: 460 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 516 markets, would have won 353, +478.82 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 239 markets, would have won 190, +645.62 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 24 markets, would have won 17, +21.89 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 571/618 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4284 · valid comparisons: 3930
- Missing/untrusted: 82 sampling gaps (>6s hole or <20 samples), 240 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.07, typical gap $8.02, worst $359.05
- Coinbase would have named the wrong winner: 96/3930 (2.4%)
- Rounds settling within $10 of the target: 408, wrong winner 90 (22%)
- Rounds settling within $25 of the target: 1003, wrong winner 96 (10%)
- Rounds settling within $50 of the target: 1785, wrong winner 96 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 616 (goal: 300)
- Simulated paper trades: 158 · no-trade (expired/unconfirmed): 458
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
| 5s | 274/616 | 342 | 0 | +275.02 |
| 10s | 254/616 | 362 | 0 | +213.47 |
| 20s | 217/616 | 399 | 0 | +29.25 |
| 30s | 158/616 | 458 | 0 | -169.02 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 390 · loops: 643407 · loops over 5s: 33 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

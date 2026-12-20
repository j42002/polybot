# polybot report

Updated 2026-12-20 16:27 UTC | 33008 checkpoints logged | 30336 graded | 6708 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6660 settled rounds observed · 880 alerts (862 delivered) · **228 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 141/6360 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 649
2. **Model vs market accuracy (Brier, lower is better):** model 0.1538 vs market 0.1573 on 6660 rounds -> model sharper
3. **Simulated profit after fees:** -224.34 on 228 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.54 to +0.57
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 228 trades at the live 0.11 coefficient -243.99 · zero fee -99.94. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 431/862 · 10s 385/862 · 20s 323/862 · 30s 228/862
5. **Max drawdown:** -272.47
6. **Loop health and missing data:** 638 runs, stalls over 5s 63/1052525 loops, longest BTC price gap 1162.7s · checks with no market quote 2558/32736 (book fallback used 11285) · bad close samples 148 · undelivered alerts 18 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 228/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 228/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 528/861 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 228 tickets at every delay (right 96/228): 5s -310.73 · 10s -316.37 · 20s -309.98 · 30s -224.34. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 203, of which right 140/203. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5585 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5540 | 65.8% | 65.5% | +0.003 | -0.009 to +0.015 | $+168.04 | NO EDGE |
| Lean (bet the side BTC is on now) | 5548 | 67.9% | 67.8% | +0.001 | -0.011 to +0.013 | $+68.25 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2737 | 44.1% | 38.0% | +0.061 | +0.044 to +0.078 | $+1668.06 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1054 | 63.1% | 50.6% | +0.125 | +0.096 to +0.154 | $+1317.45 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2093 -> **model is sharper**

## 3:30 left (5920 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5860 | 65.9% | 64.5% | +0.013 | +0.002 to +0.024 | $+764.97 | PASSES |
| Lean (bet the side BTC is on now) | 5873 | 72.7% | 72.0% | +0.007 | -0.004 to +0.018 | $+419.43 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3355 | 37.4% | 32.7% | +0.047 | +0.032 to +0.061 | $+1567.06 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 641 | 63.5% | 51.1% | +0.124 | +0.087 to +0.160 | $+792.87 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1882 -> **model is sharper**

## 3:00 left (6033 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5946 | 66.1% | 63.7% | +0.024 | +0.014 to +0.035 | $+1450.98 | PASSES |
| Lean (bet the side BTC is on now) | 5960 | 75.7% | 75.4% | +0.004 | -0.007 to +0.014 | $+225.91 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3780 | 31.6% | 27.9% | +0.037 | +0.025 to +0.050 | $+1415.18 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 217 | 84.3% | 72.2% | +0.121 | +0.072 to +0.170 | $+263.06 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1683 -> **model is sharper**

## 2:00 left (6433 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6008 | 62.0% | 59.4% | +0.026 | +0.016 to +0.035 | $+1533.53 | PASSES |
| Lean (bet the side BTC is on now) | 5925 | 82.2% | 80.0% | +0.022 | +0.013 to +0.032 | $+1321.77 | PASSES |
| Edge (model beats the ask by 3c+) | 4810 | 21.8% | 19.7% | +0.021 | +0.012 to +0.031 | $+1025.75 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 183 | 91.3% | 72.5% | +0.187 | +0.145 to +0.229 | $+342.44 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1283 vs market 0.1288 -> **model is sharper**

## 1:00 left (6365 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4763 | 49.6% | 46.6% | +0.030 | +0.022 to +0.039 | $+1447.12 | PASSES |
| Lean (bet the side BTC is on now) | 3974 | 86.7% | 81.7% | +0.049 | +0.039 to +0.060 | $+1966.13 | PASSES |
| Edge (model beats the ask by 3c+) | 5604 | 14.8% | 11.9% | +0.029 | +0.023 to +0.036 | $+1640.07 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0823 vs market 0.0884 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6674, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6672, bias $-1.51, sd $35.61 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7335 | 3773 | 55% | 57% |
| 60%-70% | 6764 | 4112 | 65% | 70% |
| 70%-80% | 5381 | 3671 | 75% | 83% |
| 80%-90% | 10845 | 4989 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6660 | 30156 | 0.1538 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6708 (6660 with decision logging, v16+)
- Markets with a signal: 1913
- Alerts attempted: 880 · delivered: 862 · delivery failed: 18
- Simulated fills (quote available, size not verified): 228
- Expired alerts: 634 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 782 markets, would have won 539, +753.07 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 343 markets, would have won 273, +909.84 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 37 markets, would have won 27, +37.01 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 811/862 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7009 · valid comparisons: 6360
- Missing/untrusted: 148 sampling gaps (>6s hole or <20 samples), 463 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.86, typical gap $16.91, worst $559.71
- Coinbase would have named the wrong winner: 141/6360 (2.2%)
- Rounds settling within $10 of the target: 746, wrong winner 130 (17%)
- Rounds settling within $25 of the target: 1822, wrong winner 137 (8%)
- Rounds settling within $50 of the target: 3192, wrong winner 137 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 861 (goal: 300)
- Simulated paper trades: 228 · no-trade (expired/unconfirmed): 633
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 96/228 = 42% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -224.34 at $10 a trade · max drawdown: -272.47

## Ticket speed (measured, not assumed)

- Tickets: 880
- Coinbase trade -> we received it: median 995 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 67 ms (worst 385)
- Decision -> Discord accepted: median 1622 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 431/861 | 430 | 0 | +523.09 |
| 10s | 385/861 | 476 | 0 | +424.42 |
| 20s | 323/861 | 538 | 0 | +110.65 |
| 30s | 228/861 | 633 | 0 | -224.34 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 638 · loops: 1052525 · loops over 5s: 63 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

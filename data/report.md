# polybot report

Updated 2026-12-14 11:20 UTC | 25132 checkpoints logged | 23833 graded | 5106 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5058 settled rounds observed · 738 alerts (724 delivered) · **192 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 118/4837 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 448
2. **Model vs market accuracy (Brier, lower is better):** model 0.1545 vs market 0.1584 on 5058 rounds -> model sharper
3. **Simulated profit after fees:** -126.18 on 192 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.32 to +1.01
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 192 trades at the live 0.11 coefficient -142.66 · zero fee -21.90. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 347/724 · 10s 319/724 · 20s 273/724 · 30s 192/724
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 481 runs, stalls over 5s 47/793519 loops, longest BTC price gap 21.8s · checks with no market quote 1185/24860 (book fallback used 9269) · bad close samples 101 · undelivered alerts 14 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 192/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 192/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 442/723 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 192 tickets at every delay (right 85/192): 5s -182.37 · 10s -188.52 · 20s -182.11 · 30s -126.18. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 155, of which right 106/155. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4513 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4473 | 65.8% | 65.5% | +0.003 | -0.010 to +0.017 | $+150.78 | NO EDGE |
| Lean (bet the side BTC is on now) | 4476 | 67.8% | 67.7% | +0.001 | -0.012 to +0.015 | $+49.86 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2243 | 45.0% | 38.2% | +0.068 | +0.050 to +0.087 | $+1531.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 871 | 63.5% | 50.6% | +0.129 | +0.098 to +0.160 | $+1123.81 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2107 -> **model is sharper**

## 3:30 left (4776 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4724 | 66.3% | 64.4% | +0.019 | +0.007 to +0.032 | $+919.42 | PASSES |
| Lean (bet the side BTC is on now) | 4730 | 72.5% | 71.8% | +0.007 | -0.005 to +0.019 | $+331.35 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2722 | 38.0% | 32.9% | +0.051 | +0.035 to +0.067 | $+1380.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 532 | 63.0% | 51.5% | +0.115 | +0.075 to +0.155 | $+611.67 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1838 vs market 0.1884 -> **model is sharper**

## 3:00 left (4830 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4753 | 66.4% | 63.4% | +0.030 | +0.018 to +0.041 | $+1408.21 | PASSES |
| Lean (bet the side BTC is on now) | 4760 | 75.7% | 75.2% | +0.005 | -0.007 to +0.017 | $+234.73 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3045 | 32.5% | 28.2% | +0.043 | +0.029 to +0.057 | $+1308.51 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 180 | 84.4% | 72.2% | +0.123 | +0.070 to +0.176 | $+221.29 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1656 vs market 0.1688 -> **model is sharper**

## 2:00 left (4877 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4538 | 61.6% | 59.4% | +0.022 | +0.012 to +0.033 | $+1019.41 | PASSES |
| Lean (bet the side BTC is on now) | 4463 | 82.7% | 80.2% | +0.025 | +0.014 to +0.035 | $+1111.39 | PASSES |
| Edge (model beats the ask by 3c+) | 3640 | 21.0% | 19.5% | +0.015 | +0.005 to +0.026 | $+564.11 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 126 | 92.1% | 73.0% | +0.190 | +0.142 to +0.238 | $+239.76 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1274 vs market 0.1267 -> **market is sharper**

## 1:00 left (4837 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3596 | 49.6% | 46.6% | +0.030 | +0.020 to +0.040 | $+1078.64 | PASSES |
| Lean (bet the side BTC is on now) | 2976 | 87.0% | 81.6% | +0.053 | +0.041 to +0.065 | $+1589.07 | PASSES |
| Edge (model beats the ask by 3c+) | 4256 | 14.6% | 11.7% | +0.029 | +0.021 to +0.037 | $+1229.38 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0814 vs market 0.0884 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5072, bias $-0.01, sd $0.23 (set BASIS_SD near 0)
- spot at open: n=5071, bias $-3.01, sd $33.27 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5858 | 2983 | 55% | 57% |
| 60%-70% | 5347 | 3224 | 65% | 71% |
| 70%-80% | 4266 | 2873 | 75% | 83% |
| 80%-90% | 8351 | 3800 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5058 | 23653 | 0.1545 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5106 (5058 with decision logging, v16+)
- Markets with a signal: 1555
- Alerts attempted: 738 · delivered: 724 · delivery failed: 14
- Simulated fills (quote available, size not verified): 192
- Expired alerts: 532 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 620 markets, would have won 423, +565.37 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 275 markets, would have won 221, +760.92 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 29 markets, would have won 21, +31.10 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 673/724 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5285 · valid comparisons: 4837
- Missing/untrusted: 101 sampling gaps (>6s hole or <20 samples), 309 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.00, typical gap $7.67, worst $359.05
- Coinbase would have named the wrong winner: 118/4837 (2.4%)
- Rounds settling within $10 of the target: 549, wrong winner 112 (20%)
- Rounds settling within $25 of the target: 1354, wrong winner 118 (9%)
- Rounds settling within $50 of the target: 2383, wrong winner 118 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 723 (goal: 300)
- Simulated paper trades: 192 · no-trade (expired/unconfirmed): 531
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 85/192 = 44% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -126.18 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 738
- Coinbase trade -> we received it: median 992 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 347/723 | 376 | 0 | +438.41 |
| 10s | 319/723 | 404 | 0 | +406.19 |
| 20s | 273/723 | 450 | 0 | +175.12 |
| 30s | 192/723 | 531 | 0 | -126.18 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 481 · loops: 793519 · loops over 5s: 47 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

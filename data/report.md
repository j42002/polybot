# polybot report

Updated 2026-12-06 18:22 UTC | 15110 checkpoints logged | 14539 graded | 3075 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3027 settled rounds observed · 466 alerts (459 delivered) · **122 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 84/2920 valid rounds (2.9%) where Coinbase points at the wrong winner · missing 220
2. **Model vs market accuracy (Brier, lower is better):** model 0.1552 vs market 0.1586 on 3027 rounds -> model sharper
3. **Simulated profit after fees:** -163.64 on 122 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.39 to +0.70
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 122 trades at the live 0.11 coefficient -174.04 · zero fee -97.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 209/459 · 10s 196/459 · 20s 167/459 · 30s 122/459
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 286 runs, stalls over 5s 23/471827 loops, longest BTC price gap 21.8s · checks with no market quote 457/14838 (book fallback used 5895) · bad close samples 60 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 122/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 122/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 273/458 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 122 tickets at every delay (right 51/122): 5s -179.69 · 10s -184.89 · 20s -169.64 · 30s -163.64. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 87, of which right 60/87. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2777 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2765 | 66.8% | 65.4% | +0.014 | -0.003 to +0.031 | $+398.03 | NO EDGE |
| Lean (bet the side BTC is on now) | 2768 | 68.0% | 67.6% | +0.004 | -0.013 to +0.021 | $+110.46 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1429 | 45.6% | 38.9% | +0.067 | +0.044 to +0.090 | $+955.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 597 | 62.5% | 50.8% | +0.117 | +0.078 to +0.155 | $+698.25 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2104 -> **model is sharper**

## 3:30 left (2936 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2915 | 65.8% | 64.2% | +0.015 | -0.000 to +0.031 | $+446.57 | NO EDGE |
| Lean (bet the side BTC is on now) | 2921 | 72.7% | 71.7% | +0.010 | -0.005 to +0.026 | $+300.95 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1710 | 38.0% | 33.5% | +0.045 | +0.025 to +0.065 | $+767.00 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 331 | 61.9% | 51.3% | +0.106 | +0.056 to +0.157 | $+351.96 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1882 -> **model is sharper**

## 3:00 left (2960 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2925 | 67.2% | 63.9% | +0.034 | +0.019 to +0.048 | $+981.91 | PASSES |
| Lean (bet the side BTC is on now) | 2929 | 75.9% | 75.3% | +0.006 | -0.009 to +0.021 | $+173.71 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1894 | 32.2% | 28.6% | +0.035 | +0.018 to +0.053 | $+672.30 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 123 | 87.0% | 72.1% | +0.149 | +0.088 to +0.209 | $+183.06 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1645 vs market 0.1671 -> **model is sharper**

## 2:00 left (2954 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2746 | 60.8% | 59.4% | +0.014 | +0.001 to +0.028 | $+386.86 | PASSES |
| Lean (bet the side BTC is on now) | 2695 | 82.0% | 80.2% | +0.019 | +0.005 to +0.033 | $+507.07 | PASSES |
| Edge (model beats the ask by 3c+) | 2242 | 20.9% | 19.6% | +0.013 | -0.001 to +0.026 | $+290.62 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 79 | 88.6% | 72.6% | +0.160 | +0.089 to +0.231 | $+126.63 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1285 vs market 0.1277 -> **market is sharper**

## 1:00 left (2912 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2145 | 49.4% | 46.2% | +0.032 | +0.019 to +0.045 | $+687.73 | PASSES |
| Lean (bet the side BTC is on now) | 1764 | 86.3% | 81.5% | +0.049 | +0.033 to +0.064 | $+860.30 | PASSES |
| Edge (model beats the ask by 3c+) | 2585 | 14.7% | 11.8% | +0.029 | +0.019 to +0.039 | $+744.63 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0830 vs market 0.0890 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3070, bias $-0.01, sd $0.30 (set BASIS_SD near 0)
- spot at open: n=3069, bias $-4.97, sd $38.75 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3546 | 1800 | 55% | 57% |
| 60%-70% | 3195 | 1929 | 65% | 71% |
| 70%-80% | 2625 | 1741 | 75% | 82% |
| 80%-90% | 5162 | 2291 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3027 | 14359 | 0.1552 | 0.1586 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3075 (3027 with decision logging, v16+)
- Markets with a signal: 1024
- Alerts attempted: 466 · delivered: 459 · delivery failed: 7
- Simulated fills (quote available, size not verified): 122
- Expired alerts: 337 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 404 markets, would have won 271, +318.04 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 206 markets, would have won 163, +553.61 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 19 markets, would have won 13, +14.66 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 420/459 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3140 · valid comparisons: 2920
- Missing/untrusted: 60 sampling gaps (>6s hole or <20 samples), 152 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.33, typical gap $8.69, worst $359.05
- Coinbase would have named the wrong winner: 84/2920 (2.9%)
- Rounds settling within $10 of the target: 316, wrong winner 78 (25%)
- Rounds settling within $25 of the target: 783, wrong winner 84 (11%)
- Rounds settling within $50 of the target: 1372, wrong winner 84 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 458 (goal: 300)
- Simulated paper trades: 122 · no-trade (expired/unconfirmed): 336
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 51/122 = 42% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -163.64 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 466
- Coinbase trade -> we received it: median 994 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1579 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 209/458 | 249 | 0 | +162.15 |
| 10s | 196/458 | 262 | 0 | +125.36 |
| 20s | 167/458 | 291 | 0 | +0.52 |
| 30s | 122/458 | 336 | 0 | -163.64 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 286 · loops: 471827 · loops over 5s: 23 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

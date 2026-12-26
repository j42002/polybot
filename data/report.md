# polybot report

Updated 2026-12-26 00:30 UTC | 39849 checkpoints logged | 36449 graded | 8101 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8053 settled rounds observed · 1104 alerts (1078 delivered) · **273 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 158/7686 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 797
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1576 on 8053 rounds -> model sharper
3. **Simulated profit after fees:** -279.79 on 273 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.43 to +0.38
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 273 trades at the live 0.11 coefficient -302.99 · zero fee -133.05. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 539/1078 · 10s 470/1078 · 20s 373/1078 · 30s 273/1078
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 772 runs, stalls over 5s 82/1273570 loops, longest BTC price gap 1162.7s · checks with no market quote 3287/39577 (book fallback used 13848) · bad close samples 175 · undelivered alerts 26 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 273/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 273/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 665/1077 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 273 tickets at every delay (right 115/273): 5s -368.31 · 10s -374.69 · 20s -367.74 · 30s -279.79. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 266, of which right 181/266. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6678 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6632 | 66.0% | 65.3% | +0.007 | -0.004 to +0.018 | $+472.09 | NO EDGE |
| Lean (bet the side BTC is on now) | 6641 | 67.9% | 67.5% | +0.004 | -0.007 to +0.015 | $+269.22 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3283 | 45.3% | 38.6% | +0.067 | +0.051 to +0.082 | $+2186.62 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1306 | 64.0% | 50.8% | +0.132 | +0.107 to +0.158 | $+1729.19 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2098 -> **model is sharper**

## 3:30 left (7075 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7014 | 66.0% | 64.3% | +0.017 | +0.007 to +0.027 | $+1188.36 | PASSES |
| Lean (bet the side BTC is on now) | 7027 | 72.6% | 71.8% | +0.008 | -0.002 to +0.018 | $+579.83 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4001 | 38.3% | 33.2% | +0.051 | +0.038 to +0.064 | $+2050.67 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 790 | 63.3% | 50.8% | +0.124 | +0.092 to +0.157 | $+983.10 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1838 vs market 0.1886 -> **model is sharper**

## 3:00 left (7237 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7144 | 66.2% | 63.5% | +0.026 | +0.017 to +0.036 | $+1880.56 | PASSES |
| Lean (bet the side BTC is on now) | 7160 | 75.7% | 75.0% | +0.007 | -0.003 to +0.016 | $+476.29 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4467 | 32.3% | 28.3% | +0.039 | +0.028 to +0.051 | $+1763.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 259 | 85.7% | 72.2% | +0.135 | +0.092 to +0.178 | $+350.57 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1685 -> **model is sharper**

## 2:00 left (7769 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7288 | 62.1% | 59.4% | +0.026 | +0.018 to +0.034 | $+1904.20 | PASSES |
| Lean (bet the side BTC is on now) | 7186 | 82.1% | 79.8% | +0.022 | +0.014 to +0.031 | $+1606.24 | PASSES |
| Edge (model beats the ask by 3c+) | 5792 | 22.2% | 20.0% | +0.022 | +0.013 to +0.031 | $+1273.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 221 | 91.0% | 72.2% | +0.187 | +0.149 to +0.226 | $+413.50 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1290 vs market 0.1297 -> **model is sharper**

## 1:00 left (7690 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5800 | 50.0% | 47.0% | +0.030 | +0.022 to +0.038 | $+1760.46 | PASSES |
| Lean (bet the side BTC is on now) | 4848 | 86.8% | 81.8% | +0.051 | +0.041 to +0.060 | $+2454.79 | PASSES |
| Edge (model beats the ask by 3c+) | 6762 | 14.7% | 11.9% | +0.028 | +0.022 to +0.035 | $+1926.35 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0827 vs market 0.0889 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8067, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=8065, bias $-1.46, sd $33.28 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8925 | 4565 | 55% | 57% |
| 60%-70% | 8103 | 4954 | 65% | 71% |
| 70%-80% | 6447 | 4406 | 75% | 83% |
| 80%-90% | 12963 | 5990 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8053 | 36269 | 0.1536 | 0.1576 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8101 (8053 with decision logging, v16+)
- Markets with a signal: 2363
- Alerts attempted: 1104 · delivered: 1078 · delivery failed: 26
- Simulated fills (quote available, size not verified): 273
- Expired alerts: 805 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 941 markets, would have won 649, +908.34 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 418 markets, would have won 336, +1147.27 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 7 markets, would have won 3, -5.16 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 53 markets, would have won 43, +92.32 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1023/1078 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8483 · valid comparisons: 7686
- Missing/untrusted: 175 sampling gaps (>6s hole or <20 samples), 584 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.79, typical gap $15.43, worst $559.71
- Coinbase would have named the wrong winner: 158/7686 (2.1%)
- Rounds settling within $10 of the target: 912, wrong winner 147 (16%)
- Rounds settling within $25 of the target: 2268, wrong winner 154 (7%)
- Rounds settling within $50 of the target: 3962, wrong winner 154 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1077 (goal: 300)
- Simulated paper trades: 273 · no-trade (expired/unconfirmed): 804
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 115/273 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -279.79 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1104
- Coinbase trade -> we received it: median 1005 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1618 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 539/1077 | 538 | 0 | +637.69 |
| 10s | 470/1077 | 607 | 0 | +462.89 |
| 20s | 373/1077 | 704 | 0 | +18.68 |
| 30s | 273/1077 | 804 | 0 | -279.79 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 772 · loops: 1273570 · loops over 5s: 82 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

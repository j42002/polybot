# polybot report

Updated 2026-12-11 01:46 UTC | 20691 checkpoints logged | 19832 graded | 4210 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4162 settled rounds observed · 631 alerts (623 delivered) · **159 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 96/3976 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 363
2. **Model vs market accuracy (Brier, lower is better):** model 0.1539 vs market 0.1578 on 4162 rounds -> model sharper
3. **Simulated profit after fees:** -179.62 on 159 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.95 to +0.69
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 159 trades at the live 0.11 coefficient -193.29 · zero fee -93.23. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 278/623 · 10s 257/623 · 20s 220/623 · 30s 159/623
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 395 runs, stalls over 5s 35/651654 loops, longest BTC price gap 21.8s · checks with no market quote 745/20419 (book fallback used 7726) · bad close samples 84 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 159/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 159/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 381/622 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 159 tickets at every delay (right 67/159): 5s -218.67 · 10s -226.46 · 20s -213.79 · 30s -179.62. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 119, of which right 83/119. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3781 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3743 | 66.1% | 65.4% | +0.007 | -0.008 to +0.022 | $+267.20 | NO EDGE |
| Lean (bet the side BTC is on now) | 3746 | 68.0% | 67.6% | +0.004 | -0.011 to +0.018 | $+131.40 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1905 | 45.1% | 38.1% | +0.069 | +0.049 to +0.089 | $+1323.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 758 | 63.5% | 50.6% | +0.129 | +0.095 to +0.162 | $+976.22 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2112 -> **model is sharper**

## 3:30 left (4001 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3952 | 66.5% | 64.3% | +0.022 | +0.009 to +0.035 | $+872.92 | PASSES |
| Lean (bet the side BTC is on now) | 3958 | 72.9% | 71.7% | +0.012 | -0.001 to +0.026 | $+479.85 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2296 | 38.0% | 32.9% | +0.051 | +0.033 to +0.068 | $+1159.72 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 448 | 63.2% | 51.4% | +0.118 | +0.075 to +0.161 | $+528.12 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1827 vs market 0.1871 -> **model is sharper**

## 3:00 left (4026 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3958 | 67.1% | 63.6% | +0.034 | +0.022 to +0.047 | $+1359.83 | PASSES |
| Lean (bet the side BTC is on now) | 3962 | 76.3% | 75.3% | +0.009 | -0.003 to +0.022 | $+367.24 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2552 | 32.0% | 28.1% | +0.038 | +0.023 to +0.053 | $+976.58 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 154 | 87.7% | 72.4% | +0.153 | +0.100 to +0.206 | $+235.63 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1638 vs market 0.1665 -> **model is sharper**

## 2:00 left (4038 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3733 | 61.6% | 59.4% | +0.022 | +0.010 to +0.033 | $+810.45 | PASSES |
| Lean (bet the side BTC is on now) | 3665 | 82.5% | 80.3% | +0.022 | +0.010 to +0.033 | $+794.69 | PASSES |
| Edge (model beats the ask by 3c+) | 3039 | 20.4% | 19.1% | +0.013 | +0.002 to +0.025 | $+403.90 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 99 | 89.9% | 73.0% | +0.169 | +0.109 to +0.229 | $+167.71 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1268 vs market 0.1258 -> **market is sharper**

## 1:00 left (3986 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2930 | 49.1% | 45.7% | +0.034 | +0.023 to +0.045 | $+996.36 | PASSES |
| Lean (bet the side BTC is on now) | 2398 | 86.7% | 81.2% | +0.055 | +0.041 to +0.068 | $+1312.21 | PASSES |
| Edge (model beats the ask by 3c+) | 3512 | 14.6% | 11.7% | +0.029 | +0.021 to +0.037 | $+1020.40 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0803 vs market 0.0879 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4179, bias $-0.01, sd $0.25 (set BASIS_SD near 0)
- spot at open: n=4178, bias $-3.94, sd $35.78 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4882 | 2477 | 55% | 57% |
| 60%-70% | 4394 | 2662 | 65% | 71% |
| 70%-80% | 3550 | 2382 | 75% | 83% |
| 80%-90% | 6995 | 3137 | 87% | 97% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4162 | 19652 | 0.1539 | 0.1578 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4210 (4162 with decision logging, v16+)
- Markets with a signal: 1328
- Alerts attempted: 631 · delivered: 623 · delivery failed: 8
- Simulated fills (quote available, size not verified): 159
- Expired alerts: 464 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 522 markets, would have won 357, +486.89 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 242 markets, would have won 193, +662.22 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 24 markets, would have won 17, +21.89 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 576/623 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4339 · valid comparisons: 3976
- Missing/untrusted: 84 sampling gaps (>6s hole or <20 samples), 243 not settled yet, 36 without a published settlement price
- Coinbase minus settlement: bias $-3.01, typical gap $8.01, worst $359.05
- Coinbase would have named the wrong winner: 96/3976 (2.4%)
- Rounds settling within $10 of the target: 411, wrong winner 90 (22%)
- Rounds settling within $25 of the target: 1013, wrong winner 96 (9%)
- Rounds settling within $50 of the target: 1807, wrong winner 96 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 622 (goal: 300)
- Simulated paper trades: 159 · no-trade (expired/unconfirmed): 463
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 67/159 = 42% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -179.62 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 631
- Coinbase trade -> we received it: median 975 ms (worst 11434)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1610 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 278/622 | 344 | 0 | +267.53 |
| 10s | 257/622 | 365 | 0 | +216.31 |
| 20s | 220/622 | 402 | 0 | +32.08 |
| 30s | 159/622 | 463 | 0 | -179.62 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 395 · loops: 651654 · loops over 5s: 35 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

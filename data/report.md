# polybot report

Updated 2026-12-03 09:45 UTC | 10771 checkpoints logged | 10410 graded | 2195 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2147 settled rounds observed · 337 alerts (331 delivered) · **104 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 77/2091 valid rounds (3.7%) where Coinbase points at the wrong winner · missing 116
2. **Model vs market accuracy (Brier, lower is better):** model 0.1566 vs market 0.1586 on 2147 rounds -> model sharper
3. **Simulated profit after fees:** -150.13 on 104 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.65 to +0.77
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 104 trades at the live 0.11 coefficient -159.03 · zero fee -93.85. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 167/331 · 10s 157/331 · 20s 140/331 · 30s 104/331
5. **Max drawdown:** -207.79
6. **Loop health and missing data:** 201 runs, stalls over 5s 20/331586 loops, longest BTC price gap 21.8s · checks with no market quote 265/10499 (book fallback used 4336) · bad close samples 43 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 104/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 104/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 195/331 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 104 tickets at every delay (right 43/104): 5s -166.12 · 10s -168.21 · 20s -162.96 · 30s -150.13. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 63, of which right 40/63. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2010 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2007 | 67.1% | 65.8% | +0.013 | -0.007 to +0.033 | $+268.92 | NO EDGE |
| Lean (bet the side BTC is on now) | 2010 | 67.4% | 68.0% | -0.006 | -0.026 to +0.014 | $-119.33 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1064 | 45.4% | 39.7% | +0.057 | +0.031 to +0.084 | $+610.07 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 457 | 62.6% | 51.4% | +0.112 | +0.068 to +0.156 | $+512.00 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2094 -> **model is sharper**

## 3:30 left (2103 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2093 | 66.1% | 64.7% | +0.014 | -0.004 to +0.033 | $+298.45 | NO EDGE |
| Lean (bet the side BTC is on now) | 2099 | 72.3% | 72.2% | +0.002 | -0.017 to +0.020 | $+35.03 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1239 | 36.6% | 33.3% | +0.033 | +0.009 to +0.057 | $+408.30 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 227 | 55.9% | 50.7% | +0.053 | -0.011 to +0.116 | $+119.88 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1846 vs market 0.1862 -> **model is sharper**

## 3:00 left (2109 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2089 | 67.0% | 64.0% | +0.030 | +0.013 to +0.047 | $+628.72 | PASSES |
| Lean (bet the side BTC is on now) | 2092 | 75.8% | 75.6% | +0.002 | -0.016 to +0.019 | $+32.84 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1373 | 32.1% | 29.1% | +0.031 | +0.010 to +0.051 | $+419.26 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 105 | 85.7% | 72.0% | +0.137 | +0.068 to +0.205 | $+143.70 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1646 vs market 0.1659 -> **model is sharper**

## 2:00 left (2110 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1962 | 60.4% | 58.9% | +0.015 | -0.001 to +0.031 | $+288.30 | NO EDGE |
| Lean (bet the side BTC is on now) | 1919 | 81.3% | 80.6% | +0.008 | -0.008 to +0.024 | $+152.39 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1606 | 21.0% | 19.5% | +0.015 | -0.001 to +0.031 | $+244.07 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 58 | 86.2% | 72.6% | +0.136 | +0.046 to +0.227 | $+79.05 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1297 vs market 0.1290 -> **market is sharper**

## 1:00 left (2078 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1531 | 48.5% | 45.9% | +0.027 | +0.011 to +0.042 | $+408.43 | PASSES |
| Lean (bet the side BTC is on now) | 1257 | 84.8% | 81.4% | +0.034 | +0.015 to +0.053 | $+423.95 | PASSES |
| Edge (model beats the ask by 3c+) | 1862 | 14.0% | 11.3% | +0.026 | +0.015 to +0.038 | $+489.96 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0885 vs market 0.0918 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2195, bias $-0.02, sd $0.35 (set BASIS_SD near 0)
- spot at open: n=2194, bias $-5.52, sd $22.34 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2427 | 1231 | 55% | 56% |
| 60%-70% | 2256 | 1355 | 65% | 69% |
| 70%-80% | 1895 | 1252 | 75% | 81% |
| 80%-90% | 3821 | 1641 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2147 | 10230 | 0.1566 | 0.1586 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2195 (2147 with decision logging, v16+)
- Markets with a signal: 757
- Alerts attempted: 337 · delivered: 331 · delivery failed: 6
- Simulated fills (quote available, size not verified): 104
- Expired alerts: 227 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 304 markets, would have won 196, +148.71 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 158 markets, would have won 121, +373.63 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 298/331 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2207 · valid comparisons: 2091
- Missing/untrusted: 43 sampling gaps (>6s hole or <20 samples), 73 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.60, typical gap $5.18, worst $39.36
- Coinbase would have named the wrong winner: 77/2091 (3.7%)
- Rounds settling within $10 of the target: 276, wrong winner 72 (26%)
- Rounds settling within $25 of the target: 686, wrong winner 77 (11%)
- Rounds settling within $50 of the target: 1173, wrong winner 77 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 331 (goal: 300)
- Simulated paper trades: 104 · no-trade (expired/unconfirmed): 227
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 43/104 = 41% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -150.13 at $10 a trade · max drawdown: -207.79

## Ticket speed (measured, not assumed)

- Tickets: 337
- Coinbase trade -> we received it: median 1005 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1563 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 167/331 | 164 | 0 | -3.84 |
| 10s | 157/331 | 174 | 0 | -28.51 |
| 20s | 140/331 | 191 | 0 | -61.38 |
| 30s | 104/331 | 227 | 0 | -150.13 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 201 · loops: 331586 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

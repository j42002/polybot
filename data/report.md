# polybot report

Updated 2026-12-25 20:41 UTC | 39637 checkpoints logged | 36236 graded | 8057 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8009 settled rounds observed · 1100 alerts (1074 delivered) · **273 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 157/7644 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 795
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1575 on 8009 rounds -> model sharper
3. **Simulated profit after fees:** -279.79 on 273 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.43 to +0.38
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 273 trades at the live 0.11 coefficient -302.99 · zero fee -133.05. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 538/1074 · 10s 469/1074 · 20s 373/1074 · 30s 273/1074
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 768 runs, stalls over 5s 81/1266971 loops, longest BTC price gap 1162.7s · checks with no market quote 3287/39365 (book fallback used 13746) · bad close samples 174 · undelivered alerts 26 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 273/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 273/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 662/1073 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 273 tickets at every delay (right 115/273): 5s -368.31 · 10s -374.69 · 20s -367.74 · 30s -279.79. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 265, of which right 180/265. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6635 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6589 | 66.0% | 65.3% | +0.007 | -0.004 to +0.018 | $+483.37 | NO EDGE |
| Lean (bet the side BTC is on now) | 6598 | 68.0% | 67.5% | +0.004 | -0.007 to +0.015 | $+289.69 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3263 | 45.4% | 38.7% | +0.067 | +0.052 to +0.082 | $+2182.61 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1304 | 64.1% | 50.8% | +0.133 | +0.108 to +0.159 | $+1737.84 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2035 vs market 0.2097 -> **model is sharper**

## 3:30 left (7032 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6971 | 66.0% | 64.3% | +0.017 | +0.007 to +0.027 | $+1173.21 | PASSES |
| Lean (bet the side BTC is on now) | 6984 | 72.6% | 71.8% | +0.008 | -0.002 to +0.018 | $+554.84 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3977 | 38.2% | 33.2% | +0.051 | +0.037 to +0.064 | $+2011.43 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 778 | 63.1% | 50.9% | +0.123 | +0.089 to +0.156 | $+953.14 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1838 vs market 0.1884 -> **model is sharper**

## 3:00 left (7194 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7101 | 66.1% | 63.5% | +0.026 | +0.016 to +0.035 | $+1838.41 | PASSES |
| Lean (bet the side BTC is on now) | 7117 | 75.7% | 75.1% | +0.006 | -0.003 to +0.016 | $+459.80 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4439 | 32.2% | 28.3% | +0.040 | +0.028 to +0.051 | $+1766.11 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 256 | 85.5% | 72.2% | +0.133 | +0.090 to +0.177 | $+341.49 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1684 -> **model is sharper**

## 2:00 left (7727 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7247 | 62.0% | 59.4% | +0.026 | +0.018 to +0.034 | $+1874.76 | PASSES |
| Lean (bet the side BTC is on now) | 7145 | 82.1% | 79.8% | +0.022 | +0.014 to +0.031 | $+1605.84 | PASSES |
| Edge (model beats the ask by 3c+) | 5758 | 22.1% | 20.0% | +0.022 | +0.013 to +0.031 | $+1261.32 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 219 | 90.9% | 72.3% | +0.185 | +0.147 to +0.224 | $+406.05 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1290 vs market 0.1297 -> **model is sharper**

## 1:00 left (7648 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5767 | 50.0% | 47.0% | +0.031 | +0.023 to +0.038 | $+1763.35 | PASSES |
| Lean (bet the side BTC is on now) | 4821 | 86.8% | 81.8% | +0.051 | +0.041 to +0.060 | $+2440.07 | PASSES |
| Edge (model beats the ask by 3c+) | 6725 | 14.7% | 11.9% | +0.029 | +0.022 to +0.035 | $+1918.58 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0827 vs market 0.0889 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8023, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=8021, bias $-1.47, sd $33.33 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8865 | 4536 | 55% | 57% |
| 60%-70% | 8044 | 4922 | 65% | 71% |
| 70%-80% | 6407 | 4380 | 75% | 83% |
| 80%-90% | 12909 | 5961 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8009 | 36056 | 0.1536 | 0.1575 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8057 (8009 with decision logging, v16+)
- Markets with a signal: 2344
- Alerts attempted: 1100 · delivered: 1074 · delivery failed: 26
- Simulated fills (quote available, size not verified): 273
- Expired alerts: 801 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 933 markets, would have won 644, +902.40 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 412 markets, would have won 331, +1129.03 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 7 markets, would have won 3, -5.16 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 52 markets, would have won 42, +88.74 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1019/1074 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8439 · valid comparisons: 7644
- Missing/untrusted: 174 sampling gaps (>6s hole or <20 samples), 583 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.80, typical gap $15.47, worst $559.71
- Coinbase would have named the wrong winner: 157/7644 (2.1%)
- Rounds settling within $10 of the target: 904, wrong winner 146 (16%)
- Rounds settling within $25 of the target: 2254, wrong winner 153 (7%)
- Rounds settling within $50 of the target: 3940, wrong winner 153 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1073 (goal: 300)
- Simulated paper trades: 273 · no-trade (expired/unconfirmed): 800
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 115/273 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -279.79 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1100
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1618 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 538/1073 | 535 | 0 | +627.35 |
| 10s | 469/1073 | 604 | 0 | +452.55 |
| 20s | 373/1073 | 700 | 0 | +18.68 |
| 30s | 273/1073 | 800 | 0 | -279.79 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 768 · loops: 1266971 · loops over 5s: 81 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

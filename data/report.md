# polybot report

Updated 2026-12-03 08:48 UTC | 10717 checkpoints logged | 10358 graded | 2184 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2136 settled rounds observed · 337 alerts (331 delivered) · **104 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 77/2080 valid rounds (3.7%) where Coinbase points at the wrong winner · missing 116
2. **Model vs market accuracy (Brier, lower is better):** model 0.1566 vs market 0.1587 on 2136 rounds -> model sharper
3. **Simulated profit after fees:** -150.13 on 104 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.65 to +0.77
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 104 trades at the live 0.11 coefficient -159.03 · zero fee -93.85. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 167/331 · 10s 157/331 · 20s 140/331 · 30s 104/331
5. **Max drawdown:** -207.79
6. **Loop health and missing data:** 200 runs, stalls over 5s 20/329936 loops, longest BTC price gap 21.8s · checks with no market quote 264/10445 (book fallback used 4306) · bad close samples 43 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 104/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 104/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 195/331 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 104 tickets at every delay (right 43/104): 5s -166.12 · 10s -168.21 · 20s -162.96 · 30s -150.13. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 63, of which right 40/63. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2000 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1997 | 67.0% | 65.8% | +0.012 | -0.008 to +0.032 | $+239.87 | NO EDGE |
| Lean (bet the side BTC is on now) | 2000 | 67.4% | 68.0% | -0.006 | -0.026 to +0.014 | $-127.08 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1062 | 45.4% | 39.7% | +0.057 | +0.031 to +0.084 | $+609.14 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 455 | 62.6% | 51.4% | +0.112 | +0.068 to +0.156 | $+511.06 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2035 vs market 0.2091 -> **model is sharper**

## 3:30 left (2092 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2082 | 65.9% | 64.6% | +0.013 | -0.005 to +0.032 | $+274.19 | NO EDGE |
| Lean (bet the side BTC is on now) | 2088 | 72.2% | 72.2% | +0.001 | -0.018 to +0.019 | $+10.77 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1235 | 36.6% | 33.3% | +0.033 | +0.010 to +0.057 | $+410.02 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 227 | 55.9% | 50.7% | +0.053 | -0.011 to +0.116 | $+119.88 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1846 vs market 0.1862 -> **model is sharper**

## 3:00 left (2098 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2078 | 67.0% | 64.0% | +0.030 | +0.013 to +0.047 | $+624.58 | PASSES |
| Lean (bet the side BTC is on now) | 2081 | 75.7% | 75.6% | +0.001 | -0.016 to +0.019 | $+21.78 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1368 | 32.1% | 29.1% | +0.030 | +0.010 to +0.051 | $+415.52 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 105 | 85.7% | 72.0% | +0.137 | +0.068 to +0.205 | $+143.70 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1646 vs market 0.1659 -> **model is sharper**

## 2:00 left (2100 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1952 | 60.4% | 58.9% | +0.015 | -0.001 to +0.031 | $+293.13 | NO EDGE |
| Lean (bet the side BTC is on now) | 1909 | 81.4% | 80.6% | +0.009 | -0.008 to +0.025 | $+162.30 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1600 | 20.9% | 19.5% | +0.015 | -0.001 to +0.031 | $+234.97 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 58 | 86.2% | 72.6% | +0.136 | +0.046 to +0.227 | $+79.05 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1296 vs market 0.1290 -> **market is sharper**

## 1:00 left (2068 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1523 | 48.4% | 45.7% | +0.027 | +0.011 to +0.042 | $+405.94 | PASSES |
| Lean (bet the side BTC is on now) | 1250 | 84.7% | 81.4% | +0.033 | +0.014 to +0.052 | $+415.95 | PASSES |
| Edge (model beats the ask by 3c+) | 1855 | 14.0% | 11.3% | +0.027 | +0.015 to +0.039 | $+496.42 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0888 vs market 0.0923 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2184, bias $-0.02, sd $0.35 (set BASIS_SD near 0)
- spot at open: n=2183, bias $-5.59, sd $22.20 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2411 | 1224 | 55% | 56% |
| 60%-70% | 2242 | 1346 | 65% | 69% |
| 70%-80% | 1886 | 1246 | 75% | 80% |
| 80%-90% | 3808 | 1633 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2136 | 10178 | 0.1566 | 0.1587 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2184 (2136 with decision logging, v16+)
- Markets with a signal: 755
- Alerts attempted: 337 · delivered: 331 · delivery failed: 6
- Simulated fills (quote available, size not verified): 104
- Expired alerts: 227 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 303 markets, would have won 196, +153.35 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 157 markets, would have won 120, +368.06 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 298/331 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2196 · valid comparisons: 2080
- Missing/untrusted: 43 sampling gaps (>6s hole or <20 samples), 73 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.59, typical gap $5.08, worst $23.86
- Coinbase would have named the wrong winner: 77/2080 (3.7%)
- Rounds settling within $10 of the target: 276, wrong winner 72 (26%)
- Rounds settling within $25 of the target: 684, wrong winner 77 (11%)
- Rounds settling within $50 of the target: 1170, wrong winner 77 (7%)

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

- Runs: 200 · loops: 329936 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

# polybot report

Updated 2026-12-16 07:57 UTC | 27484 checkpoints logged | 26172 graded | 5590 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5542 settled rounds observed · 781 alerts (765 delivered) · **200 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 120/5294 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 508
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1582 on 5542 rounds -> model sharper
3. **Simulated profit after fees:** -126.06 on 200 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.26 to +1.00
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 200 trades at the live 0.11 coefficient -143.21 · zero fee -17.50. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 376/765 · 10s 344/765 · 20s 293/765 · 30s 201/765
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 528 runs, stalls over 5s 53/871051 loops, longest BTC price gap 21.8s · checks with no market quote 1198/27212 (book fallback used 10316) · bad close samples 111 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 200/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 200/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 470/763 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 200 tickets at every delay (right 89/200): 5s -179.39 · 10s -185.58 · 20s -179.17 · 30s -126.06. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 175, of which right 122/175. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4985 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4945 | 66.1% | 65.6% | +0.004 | -0.008 to +0.017 | $+210.69 | NO EDGE |
| Lean (bet the side BTC is on now) | 4948 | 67.9% | 67.9% | +0.000 | -0.012 to +0.013 | $+16.98 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2456 | 44.7% | 37.9% | +0.068 | +0.050 to +0.085 | $+1659.58 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 942 | 64.1% | 50.6% | +0.135 | +0.105 to +0.165 | $+1272.79 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2098 -> **model is sharper**

## 3:30 left (5250 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5197 | 66.3% | 64.5% | +0.017 | +0.006 to +0.029 | $+904.88 | PASSES |
| Lean (bet the side BTC is on now) | 5203 | 72.7% | 72.0% | +0.007 | -0.005 to +0.019 | $+374.21 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2979 | 37.0% | 32.5% | +0.046 | +0.030 to +0.061 | $+1356.43 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 565 | 63.2% | 51.4% | +0.118 | +0.080 to +0.157 | $+667.99 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1838 vs market 0.1875 -> **model is sharper**

## 3:00 left (5302 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5222 | 66.2% | 63.5% | +0.027 | +0.016 to +0.038 | $+1411.41 | PASSES |
| Lean (bet the side BTC is on now) | 5229 | 75.9% | 75.4% | +0.006 | -0.005 to +0.017 | $+293.35 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3342 | 31.9% | 27.8% | +0.041 | +0.027 to +0.054 | $+1362.94 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 189 | 84.1% | 72.1% | +0.121 | +0.068 to +0.173 | $+227.79 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1654 vs market 0.1684 -> **model is sharper**

## 2:00 left (5341 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4977 | 61.8% | 59.7% | +0.022 | +0.012 to +0.032 | $+1074.09 | PASSES |
| Lean (bet the side BTC is on now) | 4894 | 82.6% | 80.3% | +0.023 | +0.012 to +0.033 | $+1102.01 | PASSES |
| Edge (model beats the ask by 3c+) | 3990 | 21.0% | 19.3% | +0.017 | +0.007 to +0.027 | $+686.79 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 139 | 92.1% | 73.1% | +0.190 | +0.144 to +0.235 | $+263.62 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1272 vs market 0.1270 -> **market is sharper**

## 1:00 left (5294 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3930 | 49.3% | 46.4% | +0.029 | +0.020 to +0.039 | $+1144.22 | PASSES |
| Lean (bet the side BTC is on now) | 3248 | 86.8% | 81.9% | +0.049 | +0.038 to +0.061 | $+1598.56 | PASSES |
| Edge (model beats the ask by 3c+) | 4668 | 14.7% | 11.6% | +0.030 | +0.023 to +0.038 | $+1411.58 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0811 vs market 0.0884 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5556, bias $-0.01, sd $0.22 (set BASIS_SD near 0)
- spot at open: n=5555, bias $-2.79, sd $32.61 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6402 | 3261 | 55% | 57% |
| 60%-70% | 5893 | 3541 | 65% | 70% |
| 70%-80% | 4677 | 3157 | 75% | 83% |
| 80%-90% | 9189 | 4175 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5542 | 25992 | 0.1544 | 0.1582 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5590 (5542 with decision logging, v16+)
- Markets with a signal: 1673
- Alerts attempted: 781 · delivered: 765 · delivery failed: 16
- Simulated fills (quote available, size not verified): 201
- Expired alerts: 564 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 684 markets, would have won 469, +664.59 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 291 markets, would have won 235, +811.72 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 714/765 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5802 · valid comparisons: 5294
- Missing/untrusted: 111 sampling gaps (>6s hole or <20 samples), 359 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.76, typical gap $7.42, worst $359.05
- Coinbase would have named the wrong winner: 120/5294 (2.3%)
- Rounds settling within $10 of the target: 593, wrong winner 114 (19%)
- Rounds settling within $25 of the target: 1452, wrong winner 120 (8%)
- Rounds settling within $50 of the target: 2579, wrong winner 120 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 763 (goal: 300)
- Simulated paper trades: 200 · no-trade (expired/unconfirmed): 563
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 89/200 = 44% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -126.06 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 781
- Coinbase trade -> we received it: median 988 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 375/763 | 388 | 0 | +583.80 |
| 10s | 343/763 | 420 | 0 | +516.95 |
| 20s | 292/763 | 471 | 0 | +252.62 |
| 30s | 200/763 | 563 | 0 | -126.06 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 528 · loops: 871051 · loops over 5s: 53 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

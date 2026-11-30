# polybot report

Updated 2026-11-30 05:40 UTC | 6493 checkpoints logged | 6243 graded | 1317 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1269 settled rounds observed · 226 alerts (221 delivered) · **72 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 48/1237 valid rounds (3.9%) where Coinbase points at the wrong winner · missing 71
2. **Model vs market accuracy (Brier, lower is better):** model 0.1583 vs market 0.1606 on 1269 rounds -> model sharper
3. **Simulated profit after fees:** -42.19 on 72 trades of $10 · win rate 44% vs break-even 47%, 95% range per trade -3.33 to +2.15
4. **Quote available at simulated tap (size not verified):** 5s 102/221 · 10s 99/221 · 20s 90/221 · 30s 72/221
5. **Max drawdown:** -90.32
6. **Loop health and missing data:** 119 runs, stalls over 5s 19/196297 loops, longest BTC price gap 21.8s · checks with no market quote 153/6221 (book fallback used 2504) · bad close samples 30 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 72/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 72/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 131/221 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 72 tickets at every delay (right 32/72): 5s -70.62 · 10s -72.67 · 20s -61.55 · 30s -42.19. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 30, of which right 21/30. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1222 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1219 | 68.0% | 64.9% | +0.031 | +0.005 to +0.057 | $+378.75 | PASSES |
| Lean (bet the side BTC is on now) | 1222 | 67.3% | 67.0% | +0.004 | -0.022 to +0.030 | $+46.49 | NO EDGE |
| Edge (model beats the ask by 3c+) | 653 | 50.2% | 42.7% | +0.075 | +0.041 to +0.109 | $+489.55 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 323 | 64.4% | 51.6% | +0.128 | +0.076 to +0.181 | $+414.79 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2113 -> **model is sharper**

## 3:30 left (1249 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1241 | 65.2% | 63.7% | +0.015 | -0.009 to +0.039 | $+183.01 | NO EDGE |
| Lean (bet the side BTC is on now) | 1247 | 71.0% | 71.3% | -0.003 | -0.027 to +0.021 | $-35.10 | NO EDGE |
| Edge (model beats the ask by 3c+) | 730 | 38.6% | 36.1% | +0.026 | -0.006 to +0.057 | $+187.54 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 148 | 55.4% | 51.5% | +0.039 | -0.040 to +0.118 | $+57.54 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1888 vs market 0.1893 -> **model is sharper**

## 3:00 left (1257 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1248 | 65.7% | 62.8% | +0.029 | +0.006 to +0.052 | $+362.46 | PASSES |
| Lean (bet the side BTC is on now) | 1250 | 75.0% | 74.4% | +0.006 | -0.017 to +0.029 | $+77.95 | NO EDGE |
| Edge (model beats the ask by 3c+) | 799 | 34.5% | 31.3% | +0.032 | +0.004 to +0.060 | $+257.95 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 73 | 83.6% | 72.0% | +0.116 | +0.030 to +0.202 | $+84.51 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1679 vs market 0.1707 -> **model is sharper**

## 2:00 left (1267 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1197 | 60.2% | 58.3% | +0.019 | -0.001 to +0.039 | $+225.77 | NO EDGE |
| Lean (bet the side BTC is on now) | 1169 | 81.8% | 79.8% | +0.020 | -0.001 to +0.040 | $+228.55 | NO EDGE |
| Edge (model beats the ask by 3c+) | 939 | 22.6% | 21.1% | +0.015 | -0.006 to +0.037 | $+142.70 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 39 | 84.6% | 73.5% | +0.111 | -0.002 to +0.224 | $+43.23 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1304 vs market 0.1288 -> **market is sharper**

## 1:00 left (1248 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 945 | 48.7% | 47.2% | +0.015 | -0.005 to +0.035 | $+138.27 | NO EDGE |
| Lean (bet the side BTC is on now) | 788 | 84.9% | 81.4% | +0.035 | +0.011 to +0.059 | $+278.83 | PASSES |
| Edge (model beats the ask by 3c+) | 1098 | 14.1% | 11.6% | +0.025 | +0.010 to +0.041 | $+279.21 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0895 vs market 0.0935 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1317, bias $-0.03, sd $0.45 (set BASIS_SD near 0)
- spot at open: n=1316, bias $-5.54, sd $21.17 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1505 | 760 | 55% | 56% |
| 60%-70% | 1364 | 813 | 65% | 69% |
| 70%-80% | 1149 | 756 | 75% | 80% |
| 80%-90% | 2214 | 950 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1269 | 6063 | 0.1583 | 0.1606 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1317 (1269 with decision logging, v16+)
- Markets with a signal: 514
- Alerts attempted: 226 · delivered: 221 · delivery failed: 5
- Simulated fills (quote available, size not verified): 72
- Expired alerts: 149 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 208 markets, would have won 137, +114.67 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 111 markets, would have won 82, +239.96 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 14 markets, would have won 11, +24.76 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 201/221 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1308 · valid comparisons: 1237
- Missing/untrusted: 30 sampling gaps (>6s hole or <20 samples), 41 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.77, typical gap $5.04, worst $23.86
- Coinbase would have named the wrong winner: 48/1237 (3.9%)
- Rounds settling within $10 of the target: 184, wrong winner 47 (26%)
- Rounds settling within $25 of the target: 464, wrong winner 48 (10%)
- Rounds settling within $50 of the target: 762, wrong winner 48 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 221 (goal: 300)
- Simulated paper trades: 72 · no-trade (expired/unconfirmed): 149
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 32/72 = 44% vs break-even 46.8% (price paid + fee)
- Paper P&L after fees: -42.19 at $10 a trade · max drawdown: -90.32

## Ticket speed (measured, not assumed)

- Tickets: 226
- Coinbase trade -> we received it: median 1022 ms (worst 9865)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 240)
- Decision -> Discord accepted: median 1547 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 102/221 | 119 | 0 | +45.94 |
| 10s | 99/221 | 122 | 0 | +8.27 |
| 20s | 90/221 | 131 | 0 | +27.70 |
| 30s | 72/221 | 149 | 0 | -42.19 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 119 · loops: 196297 · loops over 5s: 19 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

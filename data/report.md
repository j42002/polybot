# polybot report

Updated 2026-11-30 11:12 UTC | 6803 checkpoints logged | 6541 graded | 1381 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1333 settled rounds observed · 244 alerts (239 delivered) · **81 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 54/1301 valid rounds (4.2%) where Coinbase points at the wrong winner · missing 73
2. **Model vs market accuracy (Brier, lower is better):** model 0.1577 vs market 0.1599 on 1333 rounds -> model sharper
3. **Simulated profit after fees:** -90.37 on 81 trades of $10 · win rate 43% vs break-even 46%, 95% range per trade -3.63 to +1.40
4. **Quote available at simulated tap (size not verified):** 5s 117/239 · 10s 114/239 · 20s 103/239 · 30s 82/239
5. **Max drawdown:** -138.50
6. **Loop health and missing data:** 125 runs, stalls over 5s 19/206196 loops, longest BTC price gap 21.8s · checks with no market quote 162/6531 (book fallback used 2632) · bad close samples 30 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 81/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 81/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 140/237 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 80 tickets at every delay (right 35/80): 5s -103.17 · 10s -105.22 · 20s -94.10 · 30s -79.54. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 35, of which right 24/35. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1277 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1274 | 67.9% | 65.0% | +0.029 | +0.004 to +0.054 | $+373.07 | PASSES |
| Lean (bet the side BTC is on now) | 1277 | 67.3% | 67.0% | +0.002 | -0.023 to +0.027 | $+29.62 | NO EDGE |
| Edge (model beats the ask by 3c+) | 694 | 50.3% | 42.7% | +0.076 | +0.043 to +0.109 | $+526.95 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 339 | 64.9% | 51.9% | +0.130 | +0.079 to +0.181 | $+441.46 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2115 -> **model is sharper**

## 3:30 left (1311 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1303 | 65.3% | 63.8% | +0.015 | -0.008 to +0.039 | $+201.43 | NO EDGE |
| Lean (bet the side BTC is on now) | 1309 | 71.1% | 71.2% | -0.001 | -0.025 to +0.022 | $-13.94 | NO EDGE |
| Edge (model beats the ask by 3c+) | 771 | 39.0% | 36.2% | +0.028 | -0.002 to +0.059 | $+216.88 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 157 | 54.1% | 51.2% | +0.030 | -0.047 to +0.106 | $+46.59 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1885 vs market 0.1892 -> **model is sharper**

## 3:00 left (1318 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1309 | 66.2% | 62.8% | +0.034 | +0.012 to +0.056 | $+450.18 | PASSES |
| Lean (bet the side BTC is on now) | 1311 | 75.3% | 74.5% | +0.008 | -0.014 to +0.031 | $+108.66 | NO EDGE |
| Edge (model beats the ask by 3c+) | 840 | 34.5% | 31.4% | +0.031 | +0.004 to +0.058 | $+262.84 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 77 | 84.4% | 72.1% | +0.123 | +0.042 to +0.205 | $+94.96 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1669 vs market 0.1694 -> **model is sharper**

## 2:00 left (1327 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1251 | 59.9% | 58.2% | +0.017 | -0.003 to +0.037 | $+213.00 | NO EDGE |
| Lean (bet the side BTC is on now) | 1223 | 82.1% | 79.9% | +0.022 | +0.002 to +0.042 | $+267.98 | PASSES |
| Edge (model beats the ask by 3c+) | 985 | 22.4% | 21.0% | +0.014 | -0.007 to +0.035 | $+137.99 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 41 | 85.4% | 73.5% | +0.119 | +0.011 to +0.227 | $+48.84 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1296 vs market 0.1275 -> **market is sharper**

## 1:00 left (1308 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 986 | 48.5% | 47.0% | +0.015 | -0.005 to +0.034 | $+143.59 | NO EDGE |
| Lean (bet the side BTC is on now) | 821 | 84.8% | 81.2% | +0.035 | +0.012 to +0.059 | $+290.82 | PASSES |
| Edge (model beats the ask by 3c+) | 1155 | 14.0% | 11.5% | +0.025 | +0.010 to +0.040 | $+290.93 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0885 vs market 0.0921 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1381, bias $-0.03, sd $0.44 (set BASIS_SD near 0)
- spot at open: n=1380, bias $-5.98, sd $21.20 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1568 | 795 | 55% | 56% |
| 60%-70% | 1430 | 852 | 65% | 70% |
| 70%-80% | 1205 | 793 | 75% | 80% |
| 80%-90% | 2327 | 997 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1333 | 6361 | 0.1577 | 0.1599 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1381 (1333 with decision logging, v16+)
- Markets with a signal: 541
- Alerts attempted: 244 · delivered: 239 · delivery failed: 5
- Simulated fills (quote available, size not verified): 82
- Expired alerts: 157 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 218 markets, would have won 144, +125.02 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 114 markets, would have won 85, +252.47 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 14 markets, would have won 11, +24.76 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 214/239 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1374 · valid comparisons: 1301
- Missing/untrusted: 30 sampling gaps (>6s hole or <20 samples), 43 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.14, typical gap $5.24, worst $23.86
- Coinbase would have named the wrong winner: 54/1301 (4.2%)
- Rounds settling within $10 of the target: 191, wrong winner 51 (27%)
- Rounds settling within $25 of the target: 482, wrong winner 54 (11%)
- Rounds settling within $50 of the target: 802, wrong winner 54 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 238 (goal: 300)
- Simulated paper trades: 81 · no-trade (expired/unconfirmed): 157
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 35/81 = 43% vs break-even 46.0% (price paid + fee)
- Paper P&L after fees: -90.37 at $10 a trade · max drawdown: -138.50

## Ticket speed (measured, not assumed)

- Tickets: 244
- Coinbase trade -> we received it: median 1043 ms (worst 9865)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 240)
- Decision -> Discord accepted: median 1547 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 116/238 | 122 | 0 | +5.22 |
| 10s | 113/238 | 125 | 0 | -32.45 |
| 20s | 102/238 | 136 | 0 | -13.44 |
| 30s | 81/238 | 157 | 0 | -90.37 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 125 · loops: 206196 · loops over 5s: 19 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

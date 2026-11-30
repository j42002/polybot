# polybot report

Updated 2026-11-30 04:45 UTC | 6443 checkpoints logged | 6193 graded | 1307 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1259 settled rounds observed · 223 alerts (218 delivered) · **71 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 48/1228 valid rounds (3.9%) where Coinbase points at the wrong winner · missing 69
2. **Model vs market accuracy (Brier, lower is better):** model 0.1586 vs market 0.1611 on 1259 rounds -> model sharper
3. **Simulated profit after fees:** -31.64 on 71 trades of $10 · win rate 45% vs break-even 47%, 95% range per trade -3.21 to +2.32
4. **Quote available at simulated tap (size not verified):** 5s 99/218 · 10s 97/218 · 20s 88/218 · 30s 71/218
5. **Max drawdown:** -79.77
6. **Loop health and missing data:** 118 runs, stalls over 5s 19/194647 loops, longest BTC price gap 21.8s · checks with no market quote 153/6171 (book fallback used 2495) · bad close samples 30 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 71/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 71/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 129/218 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 71 tickets at every delay (right 32/71): 5s -60.07 · 10s -62.12 · 20s -51.00 · 30s -31.64. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 28, of which right 19/28. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1212 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1209 | 67.8% | 64.8% | +0.030 | +0.004 to +0.056 | $+361.28 | PASSES |
| Lean (bet the side BTC is on now) | 1212 | 67.2% | 66.9% | +0.003 | -0.023 to +0.029 | $+39.12 | NO EDGE |
| Edge (model beats the ask by 3c+) | 644 | 50.2% | 42.5% | +0.076 | +0.042 to +0.111 | $+491.90 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 321 | 64.5% | 51.5% | +0.129 | +0.077 to +0.182 | $+415.66 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2047 vs market 0.2120 -> **model is sharper**

## 3:30 left (1239 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1231 | 65.0% | 63.6% | +0.014 | -0.011 to +0.038 | $+166.72 | NO EDGE |
| Lean (bet the side BTC is on now) | 1237 | 70.9% | 71.2% | -0.003 | -0.027 to +0.021 | $-35.10 | NO EDGE |
| Edge (model beats the ask by 3c+) | 724 | 38.8% | 36.2% | +0.026 | -0.005 to +0.058 | $+190.34 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 147 | 55.1% | 51.4% | +0.037 | -0.043 to +0.116 | $+54.06 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1894 vs market 0.1901 -> **model is sharper**

## 3:00 left (1247 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1238 | 65.8% | 62.8% | +0.030 | +0.007 to +0.053 | $+367.75 | PASSES |
| Lean (bet the side BTC is on now) | 1240 | 75.0% | 74.4% | +0.006 | -0.017 to +0.029 | $+79.52 | NO EDGE |
| Edge (model beats the ask by 3c+) | 790 | 34.4% | 31.2% | +0.032 | +0.004 to +0.060 | $+255.08 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 71 | 83.1% | 72.0% | +0.111 | +0.023 to +0.199 | $+79.10 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1683 vs market 0.1712 -> **model is sharper**

## 2:00 left (1257 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1188 | 60.6% | 58.6% | +0.020 | +0.000 to +0.041 | $+243.53 | PASSES |
| Lean (bet the side BTC is on now) | 1162 | 81.8% | 79.8% | +0.019 | -0.001 to +0.040 | $+226.57 | NO EDGE |
| Edge (model beats the ask by 3c+) | 931 | 22.6% | 21.0% | +0.015 | -0.006 to +0.037 | $+141.53 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 39 | 84.6% | 73.5% | +0.111 | -0.002 to +0.224 | $+43.23 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1304 vs market 0.1289 -> **market is sharper**

## 1:00 left (1238 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 937 | 48.6% | 47.2% | +0.013 | -0.007 to +0.034 | $+126.41 | NO EDGE |
| Lean (bet the side BTC is on now) | 782 | 84.9% | 81.3% | +0.036 | +0.012 to +0.060 | $+284.13 | PASSES |
| Edge (model beats the ask by 3c+) | 1089 | 14.1% | 11.6% | +0.026 | +0.010 to +0.041 | $+279.71 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0892 vs market 0.0934 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1307, bias $-0.03, sd $0.45 (set BASIS_SD near 0)
- spot at open: n=1306, bias $-5.44, sd $21.20 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1504 | 759 | 55% | 56% |
| 60%-70% | 1355 | 808 | 65% | 70% |
| 70%-80% | 1140 | 751 | 75% | 80% |
| 80%-90% | 2183 | 941 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1259 | 6013 | 0.1586 | 0.1611 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1307 (1259 with decision logging, v16+)
- Markets with a signal: 511
- Alerts attempted: 223 · delivered: 218 · delivery failed: 5
- Simulated fills (quote available, size not verified): 71
- Expired alerts: 147 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 206 markets, would have won 135, +109.26 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 111 markets, would have won 82, +239.96 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 14 markets, would have won 11, +24.76 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 198/218 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1297 · valid comparisons: 1228
- Missing/untrusted: 30 sampling gaps (>6s hole or <20 samples), 39 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.72, typical gap $5.01, worst $23.86
- Coinbase would have named the wrong winner: 48/1228 (3.9%)
- Rounds settling within $10 of the target: 184, wrong winner 47 (26%)
- Rounds settling within $25 of the target: 463, wrong winner 48 (10%)
- Rounds settling within $50 of the target: 758, wrong winner 48 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 218 (goal: 300)
- Simulated paper trades: 71 · no-trade (expired/unconfirmed): 147
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 32/71 = 45% vs break-even 46.8% (price paid + fee)
- Paper P&L after fees: -31.64 at $10 a trade · max drawdown: -79.77

## Ticket speed (measured, not assumed)

- Tickets: 223
- Coinbase trade -> we received it: median 1011 ms (worst 9865)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 240)
- Decision -> Discord accepted: median 1541 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 99/218 | 119 | 0 | +42.55 |
| 10s | 97/218 | 121 | 0 | +13.30 |
| 20s | 88/218 | 130 | 0 | +32.73 |
| 30s | 71/218 | 147 | 0 | -31.64 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 118 · loops: 194647 · loops over 5s: 19 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

# polybot report

Updated 2026-11-30 06:35 UTC | 6543 checkpoints logged | 6292 graded | 1327 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1279 settled rounds observed · 229 alerts (224 delivered) · **72 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 50/1247 valid rounds (4.0%) where Coinbase points at the wrong winner · missing 72
2. **Model vs market accuracy (Brier, lower is better):** model 0.1582 vs market 0.1604 on 1279 rounds -> model sharper
3. **Simulated profit after fees:** -42.19 on 72 trades of $10 · win rate 44% vs break-even 47%, 95% range per trade -3.33 to +2.15
4. **Quote available at simulated tap (size not verified):** 5s 104/224 · 10s 101/224 · 20s 92/224 · 30s 72/224
5. **Max drawdown:** -90.32
6. **Loop health and missing data:** 120 runs, stalls over 5s 19/197947 loops, longest BTC price gap 21.8s · checks with no market quote 154/6271 (book fallback used 2529) · bad close samples 30 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 72/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 72/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 134/224 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 72 tickets at every delay (right 32/72): 5s -70.62 · 10s -72.67 · 20s -61.55 · 30s -42.19. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 32, of which right 23/32. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1231 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1228 | 68.0% | 64.9% | +0.031 | +0.005 to +0.056 | $+377.65 | PASSES |
| Lean (bet the side BTC is on now) | 1231 | 67.3% | 67.0% | +0.004 | -0.022 to +0.029 | $+44.99 | NO EDGE |
| Edge (model beats the ask by 3c+) | 659 | 50.4% | 42.7% | +0.076 | +0.042 to +0.111 | $+503.33 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 327 | 64.8% | 51.6% | +0.132 | +0.081 to +0.184 | $+433.07 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2114 -> **model is sharper**

## 3:30 left (1259 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1251 | 65.3% | 63.7% | +0.016 | -0.008 to +0.040 | $+196.49 | NO EDGE |
| Lean (bet the side BTC is on now) | 1257 | 71.0% | 71.2% | -0.002 | -0.026 to +0.022 | $-24.12 | NO EDGE |
| Edge (model beats the ask by 3c+) | 736 | 38.7% | 36.1% | +0.026 | -0.005 to +0.057 | $+190.58 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 149 | 55.7% | 51.5% | +0.042 | -0.036 to +0.121 | $+63.21 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1887 vs market 0.1891 -> **model is sharper**

## 3:00 left (1267 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1258 | 65.9% | 62.8% | +0.031 | +0.008 to +0.053 | $+383.78 | PASSES |
| Lean (bet the side BTC is on now) | 1260 | 75.2% | 74.4% | +0.007 | -0.015 to +0.030 | $+91.48 | NO EDGE |
| Edge (model beats the ask by 3c+) | 806 | 34.5% | 31.3% | +0.032 | +0.004 to +0.060 | $+257.38 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 73 | 83.6% | 72.0% | +0.116 | +0.030 to +0.202 | $+84.51 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1676 vs market 0.1704 -> **model is sharper**

## 2:00 left (1277 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1207 | 60.1% | 58.3% | +0.019 | -0.001 to +0.039 | $+228.45 | NO EDGE |
| Lean (bet the side BTC is on now) | 1179 | 81.8% | 79.9% | +0.020 | -0.001 to +0.040 | $+233.19 | NO EDGE |
| Edge (model beats the ask by 3c+) | 944 | 22.5% | 21.0% | +0.014 | -0.007 to +0.036 | $+136.12 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 39 | 84.6% | 73.5% | +0.111 | -0.002 to +0.224 | $+43.23 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1302 vs market 0.1285 -> **market is sharper**

## 1:00 left (1258 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 953 | 48.6% | 47.1% | +0.014 | -0.005 to +0.034 | $+137.43 | NO EDGE |
| Lean (bet the side BTC is on now) | 795 | 85.0% | 81.5% | +0.036 | +0.012 to +0.060 | $+284.34 | PASSES |
| Edge (model beats the ask by 3c+) | 1107 | 14.0% | 11.5% | +0.025 | +0.009 to +0.040 | $+272.74 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0893 vs market 0.0928 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1327, bias $-0.03, sd $0.45 (set BASIS_SD near 0)
- spot at open: n=1326, bias $-5.54, sd $21.09 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1516 | 767 | 55% | 56% |
| 60%-70% | 1375 | 820 | 65% | 70% |
| 70%-80% | 1160 | 762 | 75% | 80% |
| 80%-90% | 2230 | 957 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1279 | 6112 | 0.1582 | 0.1604 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1327 (1279 with decision logging, v16+)
- Markets with a signal: 519
- Alerts attempted: 229 · delivered: 224 · delivery failed: 5
- Simulated fills (quote available, size not verified): 72
- Expired alerts: 152 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 210 markets, would have won 139, +125.60 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 111 markets, would have won 82, +239.96 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 14 markets, would have won 11, +24.76 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 203/224 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1319 · valid comparisons: 1247
- Missing/untrusted: 30 sampling gaps (>6s hole or <20 samples), 42 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.81, typical gap $5.04, worst $23.86
- Coinbase would have named the wrong winner: 50/1247 (4.0%)
- Rounds settling within $10 of the target: 185, wrong winner 48 (26%)
- Rounds settling within $25 of the target: 469, wrong winner 50 (11%)
- Rounds settling within $50 of the target: 771, wrong winner 50 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 224 (goal: 300)
- Simulated paper trades: 72 · no-trade (expired/unconfirmed): 152
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 32/72 = 44% vs break-even 46.8% (price paid + fee)
- Paper P&L after fees: -42.19 at $10 a trade · max drawdown: -90.32

## Ticket speed (measured, not assumed)

- Tickets: 229
- Coinbase trade -> we received it: median 1011 ms (worst 9865)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 240)
- Decision -> Discord accepted: median 1546 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 104/224 | 120 | 0 | +58.21 |
| 10s | 101/224 | 123 | 0 | +20.54 |
| 20s | 92/224 | 132 | 0 | +39.97 |
| 30s | 72/224 | 152 | 0 | -42.19 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 120 · loops: 197947 · loops over 5s: 19 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

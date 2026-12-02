# polybot report

Updated 2026-12-02 04:43 UTC | 9151 checkpoints logged | 8840 graded | 1864 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1816 settled rounds observed · 310 alerts (304 delivered) · **97 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 64/1770 valid rounds (3.6%) where Coinbase points at the wrong winner · missing 96
2. **Model vs market accuracy (Brier, lower is better):** model 0.1565 vs market 0.1588 on 1816 rounds -> model sharper
3. **Simulated profit after fees:** -114.66 on 97 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.50 to +1.13
4. **Quote available at simulated tap (size not verified):** 5s 151/304 · 10s 142/304 · 20s 128/304 · 30s 97/304
5. **Max drawdown:** -167.79
6. **Loop health and missing data:** 170 runs, stalls over 5s 20/280436 loops, longest BTC price gap 21.8s · checks with no market quote 215/8879 (book fallback used 3662) · bad close samples 38 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 97/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 97/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 182/304 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 97 tickets at every delay (right 41/97): 5s -132.82 · 10s -134.80 · 20s -127.62 · 30s -114.66. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 54, of which right 34/54. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1711 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1708 | 67.4% | 65.7% | +0.018 | -0.004 to +0.039 | $+301.26 | NO EDGE |
| Lean (bet the side BTC is on now) | 1711 | 67.3% | 67.8% | -0.005 | -0.026 to +0.017 | $-78.38 | NO EDGE |
| Edge (model beats the ask by 3c+) | 929 | 46.7% | 40.7% | +0.060 | +0.032 to +0.089 | $+561.57 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 417 | 63.3% | 51.6% | +0.117 | +0.071 to +0.163 | $+486.37 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2095 -> **model is sharper**

## 3:30 left (1785 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1777 | 65.7% | 64.6% | +0.012 | -0.008 to +0.032 | $+206.13 | NO EDGE |
| Lean (bet the side BTC is on now) | 1783 | 72.0% | 72.0% | -0.001 | -0.021 to +0.019 | $-15.25 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1060 | 37.5% | 34.2% | +0.032 | +0.007 to +0.058 | $+343.98 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 199 | 55.3% | 50.6% | +0.046 | -0.021 to +0.114 | $+92.30 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1852 vs market 0.1865 -> **model is sharper**

## 3:00 left (1790 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1776 | 67.2% | 63.5% | +0.036 | +0.018 to +0.055 | $+645.35 | PASSES |
| Lean (bet the side BTC is on now) | 1778 | 75.8% | 75.3% | +0.004 | -0.015 to +0.023 | $+77.89 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1158 | 33.2% | 29.7% | +0.035 | +0.012 to +0.057 | $+401.57 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 99 | 86.9% | 71.9% | +0.150 | +0.082 to +0.217 | $+148.41 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1645 vs market 0.1668 -> **model is sharper**

## 2:00 left (1790 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1669 | 59.9% | 58.2% | +0.017 | +0.000 to +0.035 | $+287.96 | PASSES |
| Lean (bet the side BTC is on now) | 1630 | 81.5% | 80.2% | +0.012 | -0.005 to +0.030 | $+200.81 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1348 | 21.4% | 19.9% | +0.015 | -0.002 to +0.032 | $+201.59 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 49 | 87.8% | 72.6% | +0.151 | +0.058 to +0.244 | $+74.09 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1291 vs market 0.1281 -> **market is sharper**

## 1:00 left (1764 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1313 | 48.5% | 46.0% | +0.026 | +0.009 to +0.042 | $+335.45 | PASSES |
| Lean (bet the side BTC is on now) | 1077 | 85.0% | 81.4% | +0.036 | +0.015 to +0.056 | $+383.23 | PASSES |
| Edge (model beats the ask by 3c+) | 1574 | 14.2% | 11.4% | +0.028 | +0.015 to +0.040 | $+438.02 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0875 vs market 0.0920 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1864, bias $-0.02, sd $0.38 (set BASIS_SD near 0)
- spot at open: n=1863, bias $-5.64, sd $22.17 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2069 | 1047 | 55% | 56% |
| 60%-70% | 1905 | 1133 | 65% | 69% |
| 70%-80% | 1611 | 1060 | 75% | 80% |
| 80%-90% | 3244 | 1384 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1816 | 8660 | 0.1565 | 0.1588 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1864 (1816 with decision logging, v16+)
- Markets with a signal: 680
- Alerts attempted: 310 · delivered: 304 · delivery failed: 6
- Simulated fills (quote available, size not verified): 97
- Expired alerts: 207 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 263 markets, would have won 172, +137.50 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 146 markets, would have won 111, +334.88 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 271/304 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1866 · valid comparisons: 1770
- Missing/untrusted: 38 sampling gaps (>6s hole or <20 samples), 58 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.86, typical gap $5.14, worst $23.86
- Coinbase would have named the wrong winner: 64/1770 (3.6%)
- Rounds settling within $10 of the target: 238, wrong winner 60 (25%)
- Rounds settling within $25 of the target: 598, wrong winner 64 (11%)
- Rounds settling within $50 of the target: 1019, wrong winner 64 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 304 (goal: 300)
- Simulated paper trades: 97 · no-trade (expired/unconfirmed): 207
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 41/97 = 42% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -114.66 at $10 a trade · max drawdown: -167.79

## Ticket speed (measured, not assumed)

- Tickets: 310
- Coinbase trade -> we received it: median 1027 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1561 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 151/304 | 153 | 0 | -10.74 |
| 10s | 142/304 | 162 | 0 | -45.85 |
| 20s | 128/304 | 176 | 0 | -41.02 |
| 30s | 97/304 | 207 | 0 | -114.66 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 170 · loops: 280436 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

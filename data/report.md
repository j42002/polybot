# polybot report

Updated 2026-12-02 08:24 UTC | 9363 checkpoints logged | 9051 graded | 1907 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1859 settled rounds observed · 311 alerts (305 delivered) · **97 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 65/1810 valid rounds (3.6%) where Coinbase points at the wrong winner · missing 100
2. **Model vs market accuracy (Brier, lower is better):** model 0.1556 vs market 0.1576 on 1859 rounds -> model sharper
3. **Simulated profit after fees:** -114.66 on 97 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.50 to +1.13
4. **Quote available at simulated tap (size not verified):** 5s 151/305 · 10s 142/305 · 20s 128/305 · 30s 97/305
5. **Max drawdown:** -167.79
6. **Loop health and missing data:** 174 runs, stalls over 5s 20/287036 loops, longest BTC price gap 21.8s · checks with no market quote 215/9091 (book fallback used 3749) · bad close samples 41 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 97/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 97/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 183/305 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 97 tickets at every delay (right 41/97): 5s -132.82 · 10s -134.80 · 20s -127.62 · 30s -114.66. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 54, of which right 34/54. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1752 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1749 | 67.7% | 65.8% | +0.019 | -0.002 to +0.041 | $+340.06 | NO EDGE |
| Lean (bet the side BTC is on now) | 1752 | 67.7% | 67.9% | -0.002 | -0.023 to +0.019 | $-36.77 | NO EDGE |
| Edge (model beats the ask by 3c+) | 949 | 46.2% | 40.3% | +0.058 | +0.030 to +0.086 | $+550.86 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 420 | 63.1% | 51.6% | +0.115 | +0.069 to +0.160 | $+480.98 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2027 vs market 0.2080 -> **model is sharper**

## 3:30 left (1828 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1819 | 65.7% | 64.5% | +0.012 | -0.008 to +0.032 | $+215.04 | NO EDGE |
| Lean (bet the side BTC is on now) | 1825 | 72.1% | 72.2% | -0.000 | -0.020 to +0.019 | $-9.08 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1086 | 36.9% | 33.9% | +0.031 | +0.005 to +0.056 | $+332.99 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 200 | 55.5% | 50.7% | +0.048 | -0.019 to +0.116 | $+96.76 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1842 vs market 0.1851 -> **model is sharper**

## 3:00 left (1833 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1818 | 67.2% | 63.5% | +0.036 | +0.018 to +0.055 | $+660.66 | PASSES |
| Lean (bet the side BTC is on now) | 1820 | 76.0% | 75.3% | +0.007 | -0.012 to +0.026 | $+127.45 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1191 | 32.8% | 29.6% | +0.032 | +0.010 to +0.054 | $+383.78 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 99 | 86.9% | 71.9% | +0.150 | +0.082 to +0.217 | $+148.41 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1638 vs market 0.1657 -> **model is sharper**

## 2:00 left (1833 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1707 | 60.2% | 58.3% | +0.018 | +0.001 to +0.035 | $+311.33 | PASSES |
| Lean (bet the side BTC is on now) | 1667 | 81.8% | 80.3% | +0.015 | -0.003 to +0.032 | $+246.26 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1382 | 21.0% | 19.7% | +0.013 | -0.005 to +0.030 | $+172.76 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 50 | 88.0% | 72.5% | +0.155 | +0.064 to +0.247 | $+77.57 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1282 vs market 0.1269 -> **market is sharper**

## 1:00 left (1805 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1338 | 48.5% | 46.0% | +0.025 | +0.008 to +0.041 | $+333.47 | PASSES |
| Lean (bet the side BTC is on now) | 1097 | 85.1% | 81.5% | +0.036 | +0.016 to +0.056 | $+392.85 | PASSES |
| Edge (model beats the ask by 3c+) | 1612 | 14.1% | 11.3% | +0.027 | +0.015 to +0.040 | $+441.07 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0867 vs market 0.0910 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1907, bias $-0.02, sd $0.37 (set BASIS_SD near 0)
- spot at open: n=1906, bias $-5.62, sd $22.12 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2108 | 1067 | 55% | 56% |
| 60%-70% | 1962 | 1163 | 65% | 70% |
| 70%-80% | 1638 | 1083 | 75% | 81% |
| 80%-90% | 3332 | 1418 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1859 | 8871 | 0.1556 | 0.1576 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1907 (1859 with decision logging, v16+)
- Markets with a signal: 685
- Alerts attempted: 311 · delivered: 305 · delivery failed: 6
- Simulated fills (quote available, size not verified): 97
- Expired alerts: 208 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 265 markets, would have won 173, +137.85 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 148 markets, would have won 112, +332.62 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 272/305 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1910 · valid comparisons: 1810
- Missing/untrusted: 41 sampling gaps (>6s hole or <20 samples), 59 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.83, typical gap $5.11, worst $23.86
- Coinbase would have named the wrong winner: 65/1810 (3.6%)
- Rounds settling within $10 of the target: 241, wrong winner 61 (25%)
- Rounds settling within $25 of the target: 605, wrong winner 65 (11%)
- Rounds settling within $50 of the target: 1035, wrong winner 65 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 305 (goal: 300)
- Simulated paper trades: 97 · no-trade (expired/unconfirmed): 208
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 41/97 = 42% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -114.66 at $10 a trade · max drawdown: -167.79

## Ticket speed (measured, not assumed)

- Tickets: 311
- Coinbase trade -> we received it: median 1023 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1561 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 151/305 | 154 | 0 | -10.74 |
| 10s | 142/305 | 163 | 0 | -45.85 |
| 20s | 128/305 | 177 | 0 | -41.02 |
| 30s | 97/305 | 208 | 0 | -114.66 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 174 · loops: 287036 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

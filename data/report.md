# polybot report

Updated 2026-12-02 05:38 UTC | 9205 checkpoints logged | 8894 graded | 1875 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1827 settled rounds observed · 310 alerts (304 delivered) · **97 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 64/1781 valid rounds (3.6%) where Coinbase points at the wrong winner · missing 96
2. **Model vs market accuracy (Brier, lower is better):** model 0.1567 vs market 0.1591 on 1827 rounds -> model sharper
3. **Simulated profit after fees:** -114.66 on 97 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.50 to +1.13
4. **Quote available at simulated tap (size not verified):** 5s 151/304 · 10s 142/304 · 20s 128/304 · 30s 97/304
5. **Max drawdown:** -167.79
6. **Loop health and missing data:** 171 runs, stalls over 5s 20/282086 loops, longest BTC price gap 21.8s · checks with no market quote 215/8933 (book fallback used 3677) · bad close samples 38 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 97/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 97/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 182/304 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 97 tickets at every delay (right 41/97): 5s -132.82 · 10s -134.80 · 20s -127.62 · 30s -114.66. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 54, of which right 34/54. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1722 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1719 | 67.3% | 65.6% | +0.017 | -0.005 to +0.038 | $+289.05 | NO EDGE |
| Lean (bet the side BTC is on now) | 1722 | 67.2% | 67.8% | -0.005 | -0.027 to +0.017 | $-86.69 | NO EDGE |
| Edge (model beats the ask by 3c+) | 933 | 46.7% | 40.6% | +0.061 | +0.032 to +0.090 | $+567.59 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 418 | 63.2% | 51.7% | +0.115 | +0.069 to +0.161 | $+480.64 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2099 -> **model is sharper**

## 3:30 left (1796 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1788 | 65.7% | 64.5% | +0.011 | -0.009 to +0.031 | $+199.75 | NO EDGE |
| Lean (bet the side BTC is on now) | 1794 | 71.7% | 72.0% | -0.003 | -0.023 to +0.017 | $-48.82 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1064 | 37.6% | 34.2% | +0.034 | +0.008 to +0.060 | $+361.73 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 199 | 55.3% | 50.6% | +0.046 | -0.021 to +0.114 | $+92.30 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1856 vs market 0.1871 -> **model is sharper**

## 3:00 left (1801 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1787 | 67.2% | 63.5% | +0.036 | +0.018 to +0.055 | $+651.98 | PASSES |
| Lean (bet the side BTC is on now) | 1789 | 75.7% | 75.3% | +0.004 | -0.015 to +0.023 | $+77.72 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1166 | 33.3% | 29.8% | +0.035 | +0.012 to +0.057 | $+407.05 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 99 | 86.9% | 71.9% | +0.150 | +0.082 to +0.217 | $+148.41 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1650 vs market 0.1674 -> **model is sharper**

## 2:00 left (1801 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1680 | 60.2% | 58.3% | +0.019 | +0.002 to +0.036 | $+320.41 | PASSES |
| Lean (bet the side BTC is on now) | 1641 | 81.5% | 80.2% | +0.013 | -0.004 to +0.031 | $+216.07 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1355 | 21.3% | 19.9% | +0.015 | -0.003 to +0.032 | $+200.19 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 49 | 87.8% | 72.6% | +0.151 | +0.058 to +0.244 | $+74.09 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1292 vs market 0.1283 -> **market is sharper**

## 1:00 left (1774 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1320 | 48.6% | 46.0% | +0.026 | +0.009 to +0.043 | $+341.77 | PASSES |
| Lean (bet the side BTC is on now) | 1084 | 85.0% | 81.4% | +0.036 | +0.016 to +0.056 | $+390.67 | PASSES |
| Edge (model beats the ask by 3c+) | 1582 | 14.2% | 11.4% | +0.028 | +0.015 to +0.040 | $+441.29 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0873 vs market 0.0919 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1875, bias $-0.02, sd $0.38 (set BASIS_SD near 0)
- spot at open: n=1874, bias $-5.63, sd $22.15 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2089 | 1057 | 55% | 56% |
| 60%-70% | 1918 | 1142 | 65% | 69% |
| 70%-80% | 1619 | 1067 | 75% | 80% |
| 80%-90% | 3257 | 1393 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1827 | 8714 | 0.1567 | 0.1591 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1875 (1827 with decision logging, v16+)
- Markets with a signal: 681
- Alerts attempted: 310 · delivered: 304 · delivery failed: 6
- Simulated fills (quote available, size not verified): 97
- Expired alerts: 207 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 263 markets, would have won 172, +137.50 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 147 markets, would have won 111, +329.15 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 271/304 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1877 · valid comparisons: 1781
- Missing/untrusted: 38 sampling gaps (>6s hole or <20 samples), 58 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.84, typical gap $5.13, worst $23.86
- Coinbase would have named the wrong winner: 64/1781 (3.6%)
- Rounds settling within $10 of the target: 239, wrong winner 60 (25%)
- Rounds settling within $25 of the target: 600, wrong winner 64 (11%)
- Rounds settling within $50 of the target: 1026, wrong winner 64 (6%)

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

- Runs: 171 · loops: 282086 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

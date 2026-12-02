# polybot report

Updated 2026-12-02 03:48 UTC | 9097 checkpoints logged | 8792 graded | 1853 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1805 settled rounds observed · 310 alerts (304 delivered) · **97 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 64/1759 valid rounds (3.6%) where Coinbase points at the wrong winner · missing 96
2. **Model vs market accuracy (Brier, lower is better):** model 0.1565 vs market 0.1589 on 1805 rounds -> model sharper
3. **Simulated profit after fees:** -114.66 on 97 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.50 to +1.13
4. **Quote available at simulated tap (size not verified):** 5s 151/304 · 10s 142/304 · 20s 128/304 · 30s 97/304
5. **Max drawdown:** -167.79
6. **Loop health and missing data:** 169 runs, stalls over 5s 20/278786 loops, longest BTC price gap 21.8s · checks with no market quote 212/8825 (book fallback used 3630) · bad close samples 38 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 97/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 97/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 182/304 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 97 tickets at every delay (right 41/97): 5s -132.82 · 10s -134.80 · 20s -127.62 · 30s -114.66. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 54, of which right 34/54. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1704 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1701 | 67.4% | 65.6% | +0.018 | -0.004 to +0.040 | $+307.22 | NO EDGE |
| Lean (bet the side BTC is on now) | 1704 | 67.3% | 67.7% | -0.004 | -0.026 to +0.017 | $-72.42 | NO EDGE |
| Edge (model beats the ask by 3c+) | 925 | 46.7% | 40.8% | +0.059 | +0.031 to +0.088 | $+550.03 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 417 | 63.3% | 51.6% | +0.117 | +0.071 to +0.163 | $+486.37 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2097 -> **model is sharper**

## 3:30 left (1775 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1767 | 65.7% | 64.5% | +0.012 | -0.008 to +0.032 | $+205.49 | NO EDGE |
| Lean (bet the side BTC is on now) | 1773 | 71.9% | 72.0% | -0.002 | -0.022 to +0.018 | $-31.90 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1055 | 37.6% | 34.3% | +0.034 | +0.008 to +0.060 | $+356.27 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 197 | 55.8% | 50.7% | +0.052 | -0.017 to +0.120 | $+101.55 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1853 vs market 0.1869 -> **model is sharper**

## 3:00 left (1780 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1766 | 67.3% | 63.5% | +0.037 | +0.018 to +0.056 | $+657.09 | PASSES |
| Lean (bet the side BTC is on now) | 1768 | 75.7% | 75.3% | +0.004 | -0.015 to +0.023 | $+66.20 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1153 | 33.1% | 29.7% | +0.034 | +0.012 to +0.057 | $+393.40 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 99 | 86.9% | 71.9% | +0.150 | +0.082 to +0.217 | $+148.41 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1646 vs market 0.1668 -> **model is sharper**

## 2:00 left (1779 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1658 | 60.0% | 58.3% | +0.017 | -0.000 to +0.034 | $+283.27 | NO EDGE |
| Lean (bet the side BTC is on now) | 1619 | 81.5% | 80.2% | +0.012 | -0.005 to +0.030 | $+200.57 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1342 | 21.5% | 19.9% | +0.016 | -0.002 to +0.033 | $+209.33 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 49 | 87.8% | 72.6% | +0.151 | +0.058 to +0.244 | $+74.09 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1280 -> **market is sharper**

## 1:00 left (1754 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1305 | 48.4% | 45.9% | +0.025 | +0.009 to +0.042 | $+330.87 | PASSES |
| Lean (bet the side BTC is on now) | 1071 | 85.0% | 81.4% | +0.035 | +0.015 to +0.056 | $+378.44 | PASSES |
| Edge (model beats the ask by 3c+) | 1564 | 14.0% | 11.3% | +0.027 | +0.014 to +0.040 | $+420.78 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0876 vs market 0.0917 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1853, bias $-0.02, sd $0.38 (set BASIS_SD near 0)
- spot at open: n=1852, bias $-5.71, sd $22.17 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2057 | 1042 | 55% | 56% |
| 60%-70% | 1900 | 1129 | 65% | 69% |
| 70%-80% | 1605 | 1055 | 75% | 80% |
| 80%-90% | 3219 | 1375 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1805 | 8612 | 0.1565 | 0.1589 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1853 (1805 with decision logging, v16+)
- Markets with a signal: 678
- Alerts attempted: 310 · delivered: 304 · delivery failed: 6
- Simulated fills (quote available, size not verified): 97
- Expired alerts: 207 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 263 markets, would have won 172, +137.50 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 145 markets, would have won 111, +340.42 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 17 markets, would have won 12, +15.00 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 271/304 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1855 · valid comparisons: 1759
- Missing/untrusted: 38 sampling gaps (>6s hole or <20 samples), 58 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.92, typical gap $5.10, worst $23.86
- Coinbase would have named the wrong winner: 64/1759 (3.6%)
- Rounds settling within $10 of the target: 238, wrong winner 60 (25%)
- Rounds settling within $25 of the target: 595, wrong winner 64 (11%)
- Rounds settling within $50 of the target: 1013, wrong winner 64 (6%)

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

- Runs: 169 · loops: 278786 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

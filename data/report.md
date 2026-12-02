# polybot report

Updated 2026-12-02 18:35 UTC | 9935 checkpoints logged | 9598 graded | 2024 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1976 settled rounds observed · 321 alerts (315 delivered) · **100 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 71/1927 valid rounds (3.7%) where Coinbase points at the wrong winner · missing 104
2. **Model vs market accuracy (Brier, lower is better):** model 0.1562 vs market 0.1578 on 1976 rounds -> model sharper
3. **Simulated profit after fees:** -127.91 on 100 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.55 to +0.99
4. **Quote available at simulated tap (size not verified):** 5s 156/315 · 10s 147/315 · 20s 132/315 · 30s 100/315
5. **Max drawdown:** -184.12
6. **Loop health and missing data:** 185 runs, stalls over 5s 20/305186 loops, longest BTC price gap 21.8s · checks with no market quote 241/9663 (book fallback used 3982) · bad close samples 41 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 100/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 100/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 189/315 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 100 tickets at every delay (right 42/100): 5s -144.10 · 10s -146.08 · 20s -140.74 · 30s -127.91. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 56, of which right 36/56. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1856 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1853 | 67.6% | 65.8% | +0.018 | -0.002 to +0.039 | $+339.97 | NO EDGE |
| Lean (bet the side BTC is on now) | 1856 | 67.9% | 68.0% | -0.001 | -0.022 to +0.019 | $-23.51 | NO EDGE |
| Edge (model beats the ask by 3c+) | 994 | 45.7% | 40.0% | +0.057 | +0.029 to +0.084 | $+564.27 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 434 | 62.9% | 51.5% | +0.114 | +0.069 to +0.159 | $+496.00 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2027 vs market 0.2079 -> **model is sharper**

## 3:30 left (1937 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1928 | 66.0% | 64.5% | +0.015 | -0.004 to +0.034 | $+289.75 | NO EDGE |
| Lean (bet the side BTC is on now) | 1934 | 72.4% | 72.2% | +0.002 | -0.017 to +0.021 | $+38.24 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1145 | 36.4% | 33.7% | +0.028 | +0.003 to +0.052 | $+316.07 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 208 | 55.8% | 50.7% | +0.051 | -0.016 to +0.117 | $+105.23 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1847 -> **model is sharper**

## 3:00 left (1943 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1925 | 67.0% | 63.8% | +0.032 | +0.014 to +0.050 | $+621.25 | PASSES |
| Lean (bet the side BTC is on now) | 1928 | 75.9% | 75.5% | +0.004 | -0.014 to +0.023 | $+84.48 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1266 | 32.1% | 29.3% | +0.029 | +0.007 to +0.050 | $+362.47 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 102 | 86.3% | 72.0% | +0.143 | +0.075 to +0.211 | $+146.05 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1642 vs market 0.1653 -> **model is sharper**

## 2:00 left (1946 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1812 | 60.0% | 58.6% | +0.014 | -0.003 to +0.030 | $+250.22 | NO EDGE |
| Lean (bet the side BTC is on now) | 1770 | 81.5% | 80.5% | +0.009 | -0.008 to +0.026 | $+164.50 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1475 | 20.7% | 19.6% | +0.012 | -0.005 to +0.028 | $+172.51 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 55 | 85.5% | 72.5% | +0.130 | +0.035 to +0.224 | $+71.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1297 vs market 0.1283 -> **market is sharper**

## 1:00 left (1916 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1414 | 48.5% | 46.0% | +0.025 | +0.009 to +0.041 | $+355.71 | PASSES |
| Lean (bet the side BTC is on now) | 1159 | 84.7% | 81.4% | +0.033 | +0.013 to +0.053 | $+380.13 | PASSES |
| Edge (model beats the ask by 3c+) | 1716 | 14.0% | 11.3% | +0.027 | +0.015 to +0.039 | $+464.76 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0883 vs market 0.0918 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2024, bias $-0.02, sd $0.36 (set BASIS_SD near 0)
- spot at open: n=2023, bias $-5.62, sd $22.03 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2232 | 1128 | 55% | 56% |
| 60%-70% | 2068 | 1234 | 65% | 70% |
| 70%-80% | 1751 | 1158 | 75% | 81% |
| 80%-90% | 3536 | 1512 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1976 | 9418 | 0.1562 | 0.1578 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2024 (1976 with decision logging, v16+)
- Markets with a signal: 711
- Alerts attempted: 321 · delivered: 315 · delivery failed: 6
- Simulated fills (quote available, size not verified): 100
- Expired alerts: 215 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 280 markets, would have won 180, +124.72 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 151 markets, would have won 115, +346.24 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 282/315 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2031 · valid comparisons: 1927
- Missing/untrusted: 41 sampling gaps (>6s hole or <20 samples), 63 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.82, typical gap $5.01, worst $23.86
- Coinbase would have named the wrong winner: 71/1927 (3.7%)
- Rounds settling within $10 of the target: 258, wrong winner 67 (26%)
- Rounds settling within $25 of the target: 636, wrong winner 71 (11%)
- Rounds settling within $50 of the target: 1097, wrong winner 71 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 315 (goal: 300)
- Simulated paper trades: 100 · no-trade (expired/unconfirmed): 215
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 42/100 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -127.91 at $10 a trade · max drawdown: -184.12

## Ticket speed (measured, not assumed)

- Tickets: 321
- Coinbase trade -> we received it: median 1011 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 278)
- Decision -> Discord accepted: median 1563 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 156/315 | 159 | 0 | +6.61 |
| 10s | 147/315 | 168 | 0 | -28.50 |
| 20s | 132/315 | 183 | 0 | -41.94 |
| 30s | 100/315 | 215 | 0 | -127.91 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 185 · loops: 305186 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

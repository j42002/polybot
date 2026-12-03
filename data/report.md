# polybot report

Updated 2026-12-03 03:07 UTC | 10403 checkpoints logged | 10049 graded | 2119 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2071 settled rounds observed · 329 alerts (323 delivered) · **104 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 75/2018 valid rounds (3.7%) where Coinbase points at the wrong winner · missing 112
2. **Model vs market accuracy (Brier, lower is better):** model 0.1567 vs market 0.1586 on 2071 rounds -> model sharper
3. **Simulated profit after fees:** -150.13 on 104 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.65 to +0.77
4. **Quote available at simulated tap (size not verified):** 5s 162/323 · 10s 153/323 · 20s 137/323 · 30s 104/323
5. **Max drawdown:** -207.79
6. **Loop health and missing data:** 194 runs, stalls over 5s 20/320036 loops, longest BTC price gap 21.8s · checks with no market quote 257/10131 (book fallback used 4156) · bad close samples 42 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 104/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 104/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 192/323 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 104 tickets at every delay (right 43/104): 5s -166.12 · 10s -168.21 · 20s -162.96 · 30s -150.13. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 58, of which right 38/58. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1943 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1940 | 67.3% | 65.9% | +0.015 | -0.006 to +0.035 | $+282.91 | NO EDGE |
| Lean (bet the side BTC is on now) | 1943 | 67.4% | 68.1% | -0.007 | -0.027 to +0.013 | $-134.55 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1032 | 45.3% | 39.8% | +0.055 | +0.028 to +0.083 | $+572.67 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 444 | 62.8% | 51.4% | +0.114 | +0.069 to +0.159 | $+506.30 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2088 -> **model is sharper**

## 3:30 left (2029 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2020 | 66.0% | 64.6% | +0.014 | -0.004 to +0.033 | $+292.03 | NO EDGE |
| Lean (bet the side BTC is on now) | 2026 | 72.3% | 72.2% | +0.000 | -0.018 to +0.019 | $+9.78 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1195 | 36.7% | 33.4% | +0.033 | +0.009 to +0.057 | $+390.93 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 218 | 56.4% | 50.7% | +0.057 | -0.007 to +0.122 | $+125.15 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1858 -> **model is sharper**

## 3:00 left (2034 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2016 | 67.1% | 63.9% | +0.032 | +0.014 to +0.050 | $+644.88 | PASSES |
| Lean (bet the side BTC is on now) | 2019 | 75.7% | 75.6% | +0.001 | -0.017 to +0.019 | $+23.33 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1316 | 32.1% | 29.1% | +0.030 | +0.009 to +0.051 | $+398.36 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 104 | 86.5% | 71.9% | +0.146 | +0.080 to +0.213 | $+152.04 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1644 vs market 0.1659 -> **model is sharper**

## 2:00 left (2037 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1895 | 60.2% | 58.7% | +0.015 | -0.002 to +0.031 | $+275.07 | NO EDGE |
| Lean (bet the side BTC is on now) | 1853 | 81.4% | 80.6% | +0.008 | -0.009 to +0.025 | $+145.85 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1550 | 20.9% | 19.5% | +0.014 | -0.003 to +0.030 | $+213.59 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 57 | 86.0% | 72.4% | +0.136 | +0.044 to +0.228 | $+77.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1303 vs market 0.1291 -> **market is sharper**

## 1:00 left (2006 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1483 | 48.3% | 45.7% | +0.026 | +0.010 to +0.042 | $+386.21 | PASSES |
| Lean (bet the side BTC is on now) | 1217 | 84.9% | 81.3% | +0.036 | +0.017 to +0.055 | $+439.73 | PASSES |
| Edge (model beats the ask by 3c+) | 1797 | 14.1% | 11.4% | +0.027 | +0.015 to +0.039 | $+484.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0887 vs market 0.0925 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2119, bias $-0.02, sd $0.35 (set BASIS_SD near 0)
- spot at open: n=2118, bias $-5.46, sd $21.84 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2329 | 1180 | 55% | 56% |
| 60%-70% | 2177 | 1301 | 65% | 69% |
| 70%-80% | 1840 | 1216 | 75% | 80% |
| 80%-90% | 3692 | 1579 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2071 | 9869 | 0.1567 | 0.1586 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2119 (2071 with decision logging, v16+)
- Markets with a signal: 734
- Alerts attempted: 329 · delivered: 323 · delivery failed: 6
- Simulated fills (quote available, size not verified): 104
- Expired alerts: 219 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 293 markets, would have won 191, +161.78 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 154 markets, would have won 118, +361.35 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 290/323 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2130 · valid comparisons: 2018
- Missing/untrusted: 42 sampling gaps (>6s hole or <20 samples), 70 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.59, typical gap $5.09, worst $23.86
- Coinbase would have named the wrong winner: 75/2018 (3.7%)
- Rounds settling within $10 of the target: 272, wrong winner 70 (26%)
- Rounds settling within $25 of the target: 676, wrong winner 75 (11%)
- Rounds settling within $50 of the target: 1153, wrong winner 75 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 323 (goal: 300)
- Simulated paper trades: 104 · no-trade (expired/unconfirmed): 219
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 43/104 = 41% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -150.13 at $10 a trade · max drawdown: -207.79

## Ticket speed (measured, not assumed)

- Tickets: 329
- Coinbase trade -> we received it: median 1001 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 278)
- Decision -> Discord accepted: median 1571 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 162/323 | 161 | 0 | +5.56 |
| 10s | 153/323 | 170 | 0 | -29.66 |
| 20s | 137/323 | 186 | 0 | -55.39 |
| 30s | 104/323 | 219 | 0 | -150.13 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 194 · loops: 320036 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

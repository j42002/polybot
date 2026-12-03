# polybot report

Updated 2026-12-03 05:01 UTC | 10509 checkpoints logged | 10154 graded | 2141 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2093 settled rounds observed · 332 alerts (326 delivered) · **104 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 75/2039 valid rounds (3.7%) where Coinbase points at the wrong winner · missing 113
2. **Model vs market accuracy (Brier, lower is better):** model 0.1566 vs market 0.1585 on 2093 rounds -> model sharper
3. **Simulated profit after fees:** -150.13 on 104 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.65 to +0.77
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 104 trades at the live 0.11 coefficient -159.03 · zero fee -93.85. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 164/326 · 10s 154/326 · 20s 138/326 · 30s 104/326
5. **Max drawdown:** -207.79
6. **Loop health and missing data:** 196 runs, stalls over 5s 20/323336 loops, longest BTC price gap 21.8s · checks with no market quote 258/10237 (book fallback used 4213) · bad close samples 43 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 104/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 104/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 193/326 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 104 tickets at every delay (right 43/104): 5s -166.12 · 10s -168.21 · 20s -162.96 · 30s -150.13. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 60, of which right 39/60. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1963 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1960 | 67.3% | 65.8% | +0.015 | -0.006 to +0.035 | $+284.91 | NO EDGE |
| Lean (bet the side BTC is on now) | 1963 | 67.4% | 68.1% | -0.007 | -0.027 to +0.013 | $-134.15 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1038 | 45.2% | 39.7% | +0.055 | +0.027 to +0.082 | $+565.73 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 445 | 62.7% | 51.4% | +0.113 | +0.068 to +0.157 | $+501.87 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2035 vs market 0.2087 -> **model is sharper**

## 3:30 left (2050 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2041 | 65.9% | 64.6% | +0.013 | -0.005 to +0.032 | $+274.29 | NO EDGE |
| Lean (bet the side BTC is on now) | 2047 | 72.3% | 72.2% | +0.001 | -0.018 to +0.020 | $+22.24 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1210 | 36.7% | 33.4% | +0.033 | +0.009 to +0.057 | $+399.85 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 222 | 56.3% | 50.7% | +0.056 | -0.008 to +0.120 | $+125.22 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1842 vs market 0.1856 -> **model is sharper**

## 3:00 left (2056 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2038 | 67.0% | 63.9% | +0.031 | +0.014 to +0.049 | $+632.56 | PASSES |
| Lean (bet the side BTC is on now) | 2041 | 75.7% | 75.6% | +0.001 | -0.016 to +0.019 | $+27.94 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1331 | 32.0% | 29.0% | +0.030 | +0.009 to +0.051 | $+394.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 104 | 86.5% | 71.9% | +0.146 | +0.080 to +0.213 | $+152.04 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1642 vs market 0.1655 -> **model is sharper**

## 2:00 left (2058 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1914 | 60.1% | 58.8% | +0.013 | -0.003 to +0.030 | $+254.54 | NO EDGE |
| Lean (bet the side BTC is on now) | 1872 | 81.4% | 80.6% | +0.008 | -0.009 to +0.024 | $+143.26 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1566 | 20.8% | 19.5% | +0.013 | -0.003 to +0.029 | $+202.95 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 57 | 86.0% | 72.4% | +0.136 | +0.044 to +0.228 | $+77.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1303 vs market 0.1289 -> **market is sharper**

## 1:00 left (2027 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1497 | 48.4% | 45.8% | +0.026 | +0.010 to +0.042 | $+388.81 | PASSES |
| Lean (bet the side BTC is on now) | 1227 | 84.8% | 81.3% | +0.035 | +0.016 to +0.054 | $+428.18 | PASSES |
| Edge (model beats the ask by 3c+) | 1818 | 14.1% | 11.4% | +0.027 | +0.015 to +0.039 | $+492.24 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0887 vs market 0.0928 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2141, bias $-0.02, sd $0.35 (set BASIS_SD near 0)
- spot at open: n=2140, bias $-5.46, sd $21.87 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2360 | 1195 | 55% | 56% |
| 60%-70% | 2200 | 1316 | 65% | 69% |
| 70%-80% | 1852 | 1224 | 75% | 81% |
| 80%-90% | 3731 | 1596 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2093 | 9974 | 0.1566 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2141 (2093 with decision logging, v16+)
- Markets with a signal: 739
- Alerts attempted: 332 · delivered: 326 · delivery failed: 6
- Simulated fills (quote available, size not verified): 104
- Expired alerts: 222 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 295 markets, would have won 192, +161.31 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 154 markets, would have won 118, +361.35 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 293/326 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2152 · valid comparisons: 2039
- Missing/untrusted: 43 sampling gaps (>6s hole or <20 samples), 70 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.55, typical gap $5.08, worst $23.86
- Coinbase would have named the wrong winner: 75/2039 (3.7%)
- Rounds settling within $10 of the target: 274, wrong winner 70 (26%)
- Rounds settling within $25 of the target: 681, wrong winner 75 (11%)
- Rounds settling within $50 of the target: 1164, wrong winner 75 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 326 (goal: 300)
- Simulated paper trades: 104 · no-trade (expired/unconfirmed): 222
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 43/104 = 41% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -150.13 at $10 a trade · max drawdown: -207.79

## Ticket speed (measured, not assumed)

- Tickets: 332
- Coinbase trade -> we received it: median 1011 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1571 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 164/326 | 162 | 0 | +10.07 |
| 10s | 154/326 | 172 | 0 | -14.60 |
| 20s | 138/326 | 188 | 0 | -40.33 |
| 30s | 104/326 | 222 | 0 | -150.13 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 196 · loops: 323336 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

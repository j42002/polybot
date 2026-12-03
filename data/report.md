# polybot report

Updated 2026-12-03 19:14 UTC | 11293 checkpoints logged | 10915 graded | 2302 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2254 settled rounds observed · 350 alerts (344 delivered) · **106 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 77/2185 valid rounds (3.5%) where Coinbase points at the wrong winner · missing 132
2. **Model vs market accuracy (Brier, lower is better):** model 0.1568 vs market 0.1591 on 2254 rounds -> model sharper
3. **Simulated profit after fees:** -140.99 on 106 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.54 to +0.88
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 106 trades at the live 0.11 coefficient -150.08 · zero fee -83.55. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 176/344 · 10s 166/344 · 20s 147/344 · 30s 106/344
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 211 runs, stalls over 5s 20/348086 loops, longest BTC price gap 21.8s · checks with no market quote 283/11021 (book fallback used 4550) · bad close samples 44 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 106/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 106/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 204/344 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 106 tickets at every delay (right 44/106): 5s -166.35 · 10s -168.44 · 20s -153.86 · 30s -140.99. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 70, of which right 45/70. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2102 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2090 | 66.7% | 65.8% | +0.009 | -0.011 to +0.029 | $+186.75 | NO EDGE |
| Lean (bet the side BTC is on now) | 2093 | 67.4% | 68.0% | -0.006 | -0.026 to +0.013 | $-132.78 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1105 | 45.4% | 39.4% | +0.060 | +0.034 to +0.087 | $+667.51 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 467 | 62.5% | 51.3% | +0.113 | +0.069 to +0.156 | $+526.39 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2044 vs market 0.2105 -> **model is sharper**

## 3:30 left (2206 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2185 | 66.0% | 64.6% | +0.014 | -0.004 to +0.032 | $+297.35 | NO EDGE |
| Lean (bet the side BTC is on now) | 2191 | 72.5% | 72.1% | +0.004 | -0.014 to +0.022 | $+91.60 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1294 | 36.9% | 33.3% | +0.036 | +0.013 to +0.059 | $+464.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 243 | 58.0% | 51.0% | +0.070 | +0.009 to +0.131 | $+170.83 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1852 vs market 0.1873 -> **model is sharper**

## 3:00 left (2214 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2182 | 67.1% | 64.0% | +0.031 | +0.014 to +0.048 | $+684.36 | PASSES |
| Lean (bet the side BTC is on now) | 2185 | 75.8% | 75.6% | +0.002 | -0.015 to +0.019 | $+51.32 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1431 | 31.9% | 28.9% | +0.031 | +0.010 to +0.051 | $+437.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 105 | 85.7% | 72.0% | +0.137 | +0.068 to +0.205 | $+143.70 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1648 vs market 0.1659 -> **model is sharper**

## 2:00 left (2214 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2050 | 60.7% | 59.2% | +0.016 | +0.000 to +0.031 | $+323.53 | PASSES |
| Lean (bet the side BTC is on now) | 2007 | 81.2% | 80.6% | +0.007 | -0.009 to +0.023 | $+132.30 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1675 | 21.0% | 19.3% | +0.017 | +0.001 to +0.033 | $+281.24 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 59 | 86.4% | 72.7% | +0.137 | +0.048 to +0.226 | $+80.90 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1301 vs market 0.1299 -> **market is sharper**

## 1:00 left (2179 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1594 | 48.9% | 46.1% | +0.028 | +0.013 to +0.043 | $+446.64 | PASSES |
| Lean (bet the side BTC is on now) | 1311 | 85.2% | 81.5% | +0.037 | +0.019 to +0.056 | $+486.90 | PASSES |
| Edge (model beats the ask by 3c+) | 1944 | 14.0% | 11.4% | +0.026 | +0.015 to +0.038 | $+513.94 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0874 vs market 0.0911 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2297, bias $-0.02, sd $0.34 (set BASIS_SD near 0)
- spot at open: n=2296, bias $-5.12, sd $27.59 (set BASIS_SD near 28)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2573 | 1300 | 55% | 56% |
| 60%-70% | 2369 | 1429 | 65% | 70% |
| 70%-80% | 1988 | 1312 | 75% | 80% |
| 80%-90% | 3974 | 1721 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2254 | 10735 | 0.1568 | 0.1591 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2302 (2254 with decision logging, v16+)
- Markets with a signal: 784
- Alerts attempted: 350 · delivered: 344 · delivery failed: 6
- Simulated fills (quote available, size not verified): 106
- Expired alerts: 238 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 314 markets, would have won 204, +168.33 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 162 markets, would have won 125, +396.01 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 311/344 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2317 · valid comparisons: 2185
- Missing/untrusted: 44 sampling gaps (>6s hole or <20 samples), 80 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.75, typical gap $5.84, worst $109.38
- Coinbase would have named the wrong winner: 77/2185 (3.5%)
- Rounds settling within $10 of the target: 278, wrong winner 72 (26%)
- Rounds settling within $25 of the target: 693, wrong winner 77 (11%)
- Rounds settling within $50 of the target: 1189, wrong winner 77 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 344 (goal: 300)
- Simulated paper trades: 106 · no-trade (expired/unconfirmed): 238
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 44/106 = 42% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -140.99 at $10 a trade · max drawdown: -208.79

## Ticket speed (measured, not assumed)

- Tickets: 350
- Coinbase trade -> we received it: median 995 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1573 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 176/344 | 168 | 0 | +37.52 |
| 10s | 166/344 | 178 | 0 | +12.85 |
| 20s | 147/344 | 197 | 0 | -11.01 |
| 30s | 106/344 | 238 | 0 | -140.99 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 211 · loops: 348086 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

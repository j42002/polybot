# polybot report

Updated 2026-12-04 09:30 UTC | 12081 checkpoints logged | 11646 graded | 2464 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2416 settled rounds observed · 367 alerts (361 delivered) · **109 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 78/2338 valid rounds (3.3%) where Coinbase points at the wrong winner · missing 144
2. **Model vs market accuracy (Brier, lower is better):** model 0.1564 vs market 0.1590 on 2416 rounds -> model sharper
3. **Simulated profit after fees:** -138.60 on 109 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.44 to +0.89
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 109 trades at the live 0.11 coefficient -147.91 · zero fee -79.75. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 184/361 · 10s 174/361 · 20s 152/361 · 30s 109/361
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 226 runs, stalls over 5s 20/372836 loops, longest BTC price gap 21.8s · checks with no market quote 341/11809 (book fallback used 4798) · bad close samples 48 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 109/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 109/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 216/361 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 109 tickets at every delay (right 46/109): 5s -159.63 · 10s -161.72 · 20s -151.43 · 30s -138.60. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 75, of which right 50/75. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2220 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2208 | 66.5% | 65.7% | +0.008 | -0.011 to +0.027 | $+170.29 | NO EDGE |
| Lean (bet the side BTC is on now) | 2211 | 67.5% | 67.9% | -0.005 | -0.024 to +0.015 | $-101.61 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1158 | 45.3% | 39.2% | +0.061 | +0.035 to +0.087 | $+706.28 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 484 | 62.6% | 51.2% | +0.114 | +0.071 to +0.157 | $+552.29 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2045 vs market 0.2103 -> **model is sharper**

## 3:30 left (2353 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2332 | 65.7% | 64.4% | +0.012 | -0.005 to +0.030 | $+284.71 | NO EDGE |
| Lean (bet the side BTC is on now) | 2338 | 72.5% | 72.0% | +0.005 | -0.012 to +0.023 | $+125.11 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1373 | 37.3% | 33.3% | +0.040 | +0.017 to +0.062 | $+547.75 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 256 | 59.0% | 50.9% | +0.081 | +0.021 to +0.140 | $+206.33 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1850 vs market 0.1883 -> **model is sharper**

## 3:00 left (2370 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2338 | 67.2% | 64.1% | +0.032 | +0.015 to +0.048 | $+744.67 | PASSES |
| Lean (bet the side BTC is on now) | 2341 | 75.9% | 75.5% | +0.004 | -0.013 to +0.020 | $+88.39 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1521 | 31.8% | 28.8% | +0.030 | +0.010 to +0.050 | $+455.52 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 108 | 86.1% | 72.1% | +0.140 | +0.073 to +0.207 | $+151.15 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1652 vs market 0.1662 -> **model is sharper**

## 2:00 left (2370 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2193 | 61.0% | 59.4% | +0.015 | +0.000 to +0.031 | $+338.50 | PASSES |
| Lean (bet the side BTC is on now) | 2149 | 81.5% | 80.5% | +0.010 | -0.005 to +0.026 | $+216.03 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1795 | 20.8% | 19.4% | +0.014 | -0.001 to +0.029 | $+250.06 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 64 | 87.5% | 72.6% | +0.149 | +0.066 to +0.232 | $+95.53 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1301 vs market 0.1293 -> **market is sharper**

## 1:00 left (2333 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1704 | 48.8% | 46.0% | +0.029 | +0.014 to +0.043 | $+487.50 | PASSES |
| Lean (bet the side BTC is on now) | 1400 | 85.6% | 81.4% | +0.042 | +0.024 to +0.060 | $+587.11 | PASSES |
| Edge (model beats the ask by 3c+) | 2079 | 14.1% | 11.5% | +0.027 | +0.016 to +0.038 | $+553.60 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0859 vs market 0.0902 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2459, bias $-0.01, sd $0.33 (set BASIS_SD near 0)
- spot at open: n=2458, bias $-4.75, sd $30.61 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2752 | 1402 | 55% | 57% |
| 60%-70% | 2551 | 1535 | 65% | 70% |
| 70%-80% | 2107 | 1402 | 75% | 81% |
| 80%-90% | 4225 | 1848 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2416 | 11466 | 0.1564 | 0.159 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2464 (2416 with decision logging, v16+)
- Markets with a signal: 821
- Alerts attempted: 367 · delivered: 361 · delivery failed: 6
- Simulated fills (quote available, size not verified): 109
- Expired alerts: 252 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 329 markets, would have won 216, +198.70 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 168 markets, would have won 130, +415.92 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 328/361 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2482 · valid comparisons: 2338
- Missing/untrusted: 48 sampling gaps (>6s hole or <20 samples), 88 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.62, typical gap $5.82, worst $109.38
- Coinbase would have named the wrong winner: 78/2338 (3.3%)
- Rounds settling within $10 of the target: 288, wrong winner 73 (25%)
- Rounds settling within $25 of the target: 709, wrong winner 78 (11%)
- Rounds settling within $50 of the target: 1217, wrong winner 78 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 361 (goal: 300)
- Simulated paper trades: 109 · no-trade (expired/unconfirmed): 252
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 46/109 = 42% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -138.60 at $10 a trade · max drawdown: -208.79

## Ticket speed (measured, not assumed)

- Tickets: 367
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 278)
- Decision -> Discord accepted: median 1574 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 184/361 | 177 | 0 | +96.87 |
| 10s | 174/361 | 187 | 0 | +72.20 |
| 20s | 152/361 | 209 | 0 | +19.35 |
| 30s | 109/361 | 252 | 0 | -138.60 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 226 · loops: 372836 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

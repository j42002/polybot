# polybot report

Updated 2026-12-21 21:32 UTC | 34581 checkpoints logged | 31773 graded | 7030 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6982 settled rounds observed · 931 alerts (912 delivered) · **238 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 146/6666 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 673
2. **Model vs market accuracy (Brier, lower is better):** model 0.1540 vs market 0.1577 on 6982 rounds -> model sharper
3. **Simulated profit after fees:** -251.26 on 238 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.57 to +0.46
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 238 trades at the live 0.11 coefficient -271.69 · zero fee -122.02. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 447/912 · 10s 397/912 · 20s 333/912 · 30s 238/912
5. **Max drawdown:** -299.39
6. **Loop health and missing data:** 668 runs, stalls over 5s 65/1102017 loops, longest BTC price gap 1162.7s · checks with no market quote 2693/34309 (book fallback used 11831) · bad close samples 153 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 238/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 238/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 560/911 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 238 tickets at every delay (right 100/238): 5s -347.39 · 10s -353.05 · 20s -339.21 · 30s -251.26. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 209, of which right 142/209. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5850 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5804 | 66.0% | 65.4% | +0.005 | -0.006 to +0.017 | $+315.47 | NO EDGE |
| Lean (bet the side BTC is on now) | 5813 | 67.9% | 67.6% | +0.003 | -0.009 to +0.015 | $+174.10 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2882 | 44.6% | 38.2% | +0.064 | +0.048 to +0.080 | $+1843.24 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1125 | 63.6% | 50.6% | +0.129 | +0.102 to +0.157 | $+1456.32 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2095 -> **model is sharper**

## 3:30 left (6194 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6134 | 65.8% | 64.4% | +0.014 | +0.003 to +0.025 | $+856.62 | PASSES |
| Lean (bet the side BTC is on now) | 6147 | 72.6% | 71.9% | +0.007 | -0.004 to +0.018 | $+437.05 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3506 | 37.6% | 32.9% | +0.047 | +0.033 to +0.061 | $+1639.71 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 674 | 63.1% | 51.0% | +0.121 | +0.085 to +0.156 | $+812.41 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1845 vs market 0.1884 -> **model is sharper**

## 3:00 left (6314 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6226 | 66.0% | 63.6% | +0.024 | +0.014 to +0.034 | $+1483.14 | PASSES |
| Lean (bet the side BTC is on now) | 6241 | 75.8% | 75.2% | +0.006 | -0.004 to +0.016 | $+378.93 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3953 | 31.8% | 28.1% | +0.037 | +0.025 to +0.049 | $+1465.03 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 225 | 84.0% | 72.2% | +0.118 | +0.070 to +0.166 | $+265.20 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1684 -> **model is sharper**

## 2:00 left (6744 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6309 | 62.1% | 59.5% | +0.026 | +0.017 to +0.035 | $+1622.01 | PASSES |
| Lean (bet the side BTC is on now) | 6224 | 82.2% | 80.0% | +0.023 | +0.014 to +0.032 | $+1401.57 | PASSES |
| Edge (model beats the ask by 3c+) | 5035 | 21.8% | 19.8% | +0.020 | +0.011 to +0.029 | $+1006.38 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 198 | 90.9% | 72.5% | +0.184 | +0.144 to +0.225 | $+365.26 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1292 -> **model is sharper**

## 1:00 left (6671 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5006 | 49.6% | 46.6% | +0.031 | +0.022 to +0.039 | $+1540.67 | PASSES |
| Lean (bet the side BTC is on now) | 4176 | 86.6% | 81.6% | +0.050 | +0.040 to +0.060 | $+2081.70 | PASSES |
| Edge (model beats the ask by 3c+) | 5866 | 15.0% | 11.9% | +0.031 | +0.024 to +0.037 | $+1798.62 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0828 vs market 0.0898 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6996, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6994, bias $-1.46, sd $34.96 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7739 | 3965 | 55% | 57% |
| 60%-70% | 7083 | 4317 | 65% | 70% |
| 70%-80% | 5648 | 3854 | 75% | 83% |
| 80%-90% | 11292 | 5207 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6982 | 31593 | 0.154 | 0.1577 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7030 (6982 with decision logging, v16+)
- Markets with a signal: 2031
- Alerts attempted: 931 · delivered: 912 · delivery failed: 19
- Simulated fills (quote available, size not verified): 238
- Expired alerts: 674 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 827 markets, would have won 568, +777.78 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 370 markets, would have won 295, +983.78 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 5 markets, would have won 1, -14.63 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 40 markets, would have won 30, +47.64 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 860/912 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7339 · valid comparisons: 6666
- Missing/untrusted: 153 sampling gaps (>6s hole or <20 samples), 482 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.82, typical gap $16.53, worst $559.71
- Coinbase would have named the wrong winner: 146/6666 (2.2%)
- Rounds settling within $10 of the target: 788, wrong winner 135 (17%)
- Rounds settling within $25 of the target: 1934, wrong winner 142 (7%)
- Rounds settling within $50 of the target: 3383, wrong winner 142 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 911 (goal: 300)
- Simulated paper trades: 238 · no-trade (expired/unconfirmed): 673
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 100/238 = 42% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -251.26 at $10 a trade · max drawdown: -299.39

## Ticket speed (measured, not assumed)

- Tickets: 931
- Coinbase trade -> we received it: median 996 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 614)
- Decision -> Discord accepted: median 1626 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 447/911 | 464 | 0 | +475.99 |
| 10s | 397/911 | 514 | 0 | +366.85 |
| 20s | 333/911 | 578 | 0 | +81.42 |
| 30s | 238/911 | 673 | 0 | -251.26 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 668 · loops: 1102017 · loops over 5s: 65 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

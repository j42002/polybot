# polybot report

Updated 2027-01-01 00:59 UTC | 47625 checkpoints logged | 41928 graded | 9670 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9622 settled rounds observed · 1251 alerts (1215 delivered) · **314 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 186/9191 valid rounds (2.0%) where Coinbase points at the wrong winner · missing 950
2. **Model vs market accuracy (Brier, lower is better):** model 0.1533 vs market 0.1569 on 9622 rounds -> model sharper
3. **Simulated profit after fees:** -388.30 on 314 trades of $10 · win rate 41% vs break-even 46%, 95% range per trade -2.55 to +0.07
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 314 trades at the live 0.11 coefficient -415.00 · zero fee -219.46. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 632/1215 · 10s 553/1215 · 20s 421/1215 · 30s 315/1215
5. **Max drawdown:** -436.43
6. **Loop health and missing data:** 923 runs, stalls over 5s 98/1522664 loops, longest BTC price gap 1162.7s · checks with no market quote 5584/47353 (book fallback used 15044) · bad close samples 200 · undelivered alerts 36 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 314/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 314/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 737/1213 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 314 tickets at every delay (right 129/314): 5s -479.56 · 10s -488.00 · 20s -475.79 · 30s -388.30. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 317, of which right 212/317. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7427 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7379 | 66.0% | 65.3% | +0.006 | -0.004 to +0.017 | $+471.49 | NO EDGE |
| Lean (bet the side BTC is on now) | 7390 | 67.9% | 67.5% | +0.003 | -0.007 to +0.014 | $+242.94 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3630 | 45.1% | 38.6% | +0.065 | +0.050 to +0.079 | $+2352.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1446 | 63.8% | 50.7% | +0.131 | +0.107 to +0.155 | $+1893.75 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2098 -> **model is sharper**

## 3:30 left (7942 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7878 | 65.7% | 64.2% | +0.016 | +0.006 to +0.025 | $+1233.08 | PASSES |
| Lean (bet the side BTC is on now) | 7893 | 72.5% | 71.7% | +0.008 | -0.002 to +0.018 | $+627.14 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4455 | 38.2% | 33.4% | +0.048 | +0.036 to +0.061 | $+2157.90 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 906 | 62.4% | 50.9% | +0.114 | +0.084 to +0.145 | $+1034.52 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1887 -> **model is sharper**

## 3:00 left (8190 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8090 | 65.9% | 63.5% | +0.024 | +0.015 to +0.033 | $+1962.77 | PASSES |
| Lean (bet the side BTC is on now) | 8104 | 75.7% | 74.9% | +0.008 | -0.001 to +0.017 | $+680.31 | NO EDGE |
| Edge (model beats the ask by 3c+) | 5042 | 32.3% | 28.5% | +0.039 | +0.028 to +0.049 | $+1945.97 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 290 | 85.5% | 72.2% | +0.133 | +0.093 to +0.174 | $+386.44 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1685 -> **model is sharper**

## 2:00 left (9171 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8602 | 61.7% | 59.2% | +0.025 | +0.017 to +0.033 | $+2139.84 | PASSES |
| Lean (bet the side BTC is on now) | 8478 | 81.7% | 79.6% | +0.020 | +0.013 to +0.028 | $+1736.44 | PASSES |
| Edge (model beats the ask by 3c+) | 6847 | 22.6% | 20.1% | +0.024 | +0.016 to +0.032 | $+1666.04 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 273 | 90.5% | 72.2% | +0.183 | +0.148 to +0.218 | $+499.85 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1304 vs market 0.1310 -> **model is sharper**

## 1:00 left (9198 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6961 | 50.4% | 47.2% | +0.032 | +0.025 to +0.039 | $+2222.95 | PASSES |
| Lean (bet the side BTC is on now) | 5838 | 86.5% | 81.4% | +0.051 | +0.043 to +0.060 | $+2982.84 | PASSES |
| Edge (model beats the ask by 3c+) | 8104 | 14.7% | 12.0% | +0.028 | +0.022 to +0.033 | $+2238.38 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0841 vs market 0.0901 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9636, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9634, bias $-1.37, sd $31.12 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 10209 | 5269 | 55% | 57% |
| 60%-70% | 9229 | 5675 | 65% | 71% |
| 70%-80% | 7436 | 5135 | 75% | 83% |
| 80%-90% | 15043 | 7068 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9622 | 41748 | 0.1533 | 0.1569 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9670 (9622 with decision logging, v16+)
- Markets with a signal: 2673
- Alerts attempted: 1251 · delivered: 1215 · delivery failed: 36
- Simulated fills (quote available, size not verified): 315
- Expired alerts: 900 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1078 markets, would have won 750, +1075.81 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 457 markets, would have won 368, +1249.59 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1157/1215 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 10141 · valid comparisons: 9191
- Missing/untrusted: 200 sampling gaps (>6s hole or <20 samples), 712 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.62, typical gap $14.18, worst $559.71
- Coinbase would have named the wrong winner: 186/9191 (2.0%)
- Rounds settling within $10 of the target: 1195, wrong winner 175 (15%)
- Rounds settling within $25 of the target: 2856, wrong winner 182 (6%)
- Rounds settling within $50 of the target: 4928, wrong winner 182 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1213 (goal: 300)
- Simulated paper trades: 314 · no-trade (expired/unconfirmed): 899
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 129/314 = 41% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -388.30 at $10 a trade · max drawdown: -436.43

## Ticket speed (measured, not assumed)

- Tickets: 1251
- Coinbase trade -> we received it: median 1005 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 614)
- Decision -> Discord accepted: median 1614 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 631/1213 | 582 | 0 | +628.71 |
| 10s | 552/1213 | 661 | 0 | +439.45 |
| 20s | 420/1213 | 793 | 0 | -38.63 |
| 30s | 314/1213 | 899 | 0 | -388.30 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 923 · loops: 1522664 · loops over 5s: 98 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

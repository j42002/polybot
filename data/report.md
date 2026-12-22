# polybot report

Updated 2026-12-22 21:18 UTC | 35835 checkpoints logged | 32785 graded | 7283 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7235 settled rounds observed · 970 alerts (951 delivered) · **248 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 148/6908 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 706
2. **Model vs market accuracy (Brier, lower is better):** model 0.1537 vs market 0.1576 on 7235 rounds -> model sharper
3. **Simulated profit after fees:** -316.07 on 248 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.75 to +0.20
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 248 trades at the live 0.11 coefficient -337.33 · zero fee -181.52. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 471/951 · 10s 411/951 · 20s 344/951 · 30s 248/951
5. **Max drawdown:** -364.20
6. **Loop health and missing data:** 693 runs, stalls over 5s 66/1143263 loops, longest BTC price gap 1162.7s · checks with no market quote 2940/35563 (book fallback used 12164) · bad close samples 158 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 248/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 248/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 583/950 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 248 tickets at every delay (right 102/248): 5s -410.85 · 10s -417.89 · 20s -404.02 · 30s -316.07. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 223, of which right 152/223. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6009 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5963 | 65.9% | 65.4% | +0.005 | -0.006 to +0.017 | $+313.47 | NO EDGE |
| Lean (bet the side BTC is on now) | 5972 | 67.9% | 67.6% | +0.003 | -0.008 to +0.015 | $+194.41 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2952 | 45.1% | 38.4% | +0.067 | +0.051 to +0.083 | $+1970.59 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1165 | 63.8% | 50.7% | +0.131 | +0.104 to +0.158 | $+1524.94 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2096 -> **model is sharper**

## 3:30 left (6369 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6308 | 65.9% | 64.4% | +0.015 | +0.004 to +0.025 | $+931.60 | PASSES |
| Lean (bet the side BTC is on now) | 6321 | 72.6% | 71.8% | +0.008 | -0.003 to +0.018 | $+486.08 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3607 | 37.8% | 33.0% | +0.048 | +0.034 to +0.062 | $+1729.74 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 697 | 62.8% | 51.0% | +0.119 | +0.084 to +0.153 | $+826.10 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1885 -> **model is sharper**

## 3:00 left (6499 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6409 | 66.2% | 63.6% | +0.026 | +0.016 to +0.036 | $+1652.19 | PASSES |
| Lean (bet the side BTC is on now) | 6425 | 75.8% | 75.2% | +0.006 | -0.004 to +0.016 | $+401.67 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4057 | 32.1% | 28.3% | +0.039 | +0.027 to +0.051 | $+1578.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 236 | 84.7% | 72.2% | +0.125 | +0.079 to +0.172 | $+295.78 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1682 -> **model is sharper**

## 2:00 left (6993 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6548 | 62.0% | 59.5% | +0.026 | +0.017 to +0.034 | $+1680.21 | PASSES |
| Lean (bet the side BTC is on now) | 6459 | 82.2% | 79.9% | +0.023 | +0.014 to +0.032 | $+1483.35 | PASSES |
| Edge (model beats the ask by 3c+) | 5228 | 22.1% | 20.0% | +0.021 | +0.012 to +0.030 | $+1106.49 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 205 | 91.2% | 72.5% | +0.187 | +0.148 to +0.227 | $+384.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1291 vs market 0.1299 -> **model is sharper**

## 1:00 left (6915 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5203 | 49.8% | 46.7% | +0.031 | +0.023 to +0.040 | $+1624.33 | PASSES |
| Lean (bet the side BTC is on now) | 4348 | 86.6% | 81.6% | +0.050 | +0.040 to +0.060 | $+2186.54 | PASSES |
| Edge (model beats the ask by 3c+) | 6077 | 15.0% | 11.9% | +0.030 | +0.024 to +0.037 | $+1830.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0829 vs market 0.0896 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7249, bias $-0.00, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7247, bias $-1.41, sd $34.48 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7981 | 4088 | 55% | 57% |
| 60%-70% | 7292 | 4457 | 65% | 71% |
| 70%-80% | 5836 | 3987 | 75% | 83% |
| 80%-90% | 11665 | 5386 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7235 | 32605 | 0.1537 | 0.1576 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7283 (7235 with decision logging, v16+)
- Markets with a signal: 2105
- Alerts attempted: 970 · delivered: 951 · delivery failed: 19
- Simulated fills (quote available, size not verified): 248
- Expired alerts: 703 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 854 markets, would have won 589, +811.67 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 380 markets, would have won 305, +1034.10 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 5 markets, would have won 1, -14.63 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 44 markets, would have won 34, +61.37 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 899/951 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7614 · valid comparisons: 6908
- Missing/untrusted: 158 sampling gaps (>6s hole or <20 samples), 510 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.77, typical gap $16.24, worst $559.71
- Coinbase would have named the wrong winner: 148/6908 (2.1%)
- Rounds settling within $10 of the target: 826, wrong winner 137 (17%)
- Rounds settling within $25 of the target: 2021, wrong winner 144 (7%)
- Rounds settling within $50 of the target: 3534, wrong winner 144 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 950 (goal: 300)
- Simulated paper trades: 248 · no-trade (expired/unconfirmed): 702
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 102/248 = 41% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -316.07 at $10 a trade · max drawdown: -364.20

## Ticket speed (measured, not assumed)

- Tickets: 970
- Coinbase trade -> we received it: median 999 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 471/950 | 479 | 0 | +447.43 |
| 10s | 411/950 | 539 | 0 | +316.22 |
| 20s | 344/950 | 606 | 0 | +24.36 |
| 30s | 248/950 | 702 | 0 | -316.07 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 693 · loops: 1143263 · loops over 5s: 66 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

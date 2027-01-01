# polybot report

Updated 2027-01-01 00:02 UTC | 47571 checkpoints logged | 41875 graded | 9658 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9610 settled rounds observed · 1247 alerts (1211 delivered) · **311 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 185/9179 valid rounds (2.0%) where Coinbase points at the wrong winner · missing 951
2. **Model vs market accuracy (Brier, lower is better):** model 0.1531 vs market 0.1568 on 9610 rounds -> model sharper
3. **Simulated profit after fees:** -356.71 on 311 trades of $10 · win rate 41% vs break-even 46%, 95% range per trade -2.46 to +0.17
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 311 trades at the live 0.11 coefficient -383.15 · zero fee -189.46. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 628/1211 · 10s 549/1211 · 20s 418/1211 · 30s 312/1211
5. **Max drawdown:** -404.84
6. **Loop health and missing data:** 922 runs, stalls over 5s 98/1521014 loops, longest BTC price gap 1162.7s · checks with no market quote 5581/47299 (book fallback used 15024) · bad close samples 200 · undelivered alerts 36 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 311/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 311/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 736/1208 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 311 tickets at every delay (right 129/311): 5s -448.29 · 10s -456.73 · 20s -444.53 · 30s -356.71. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 315, of which right 211/315. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7416 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7368 | 66.0% | 65.3% | +0.007 | -0.003 to +0.017 | $+516.88 | NO EDGE |
| Lean (bet the side BTC is on now) | 7379 | 67.9% | 67.6% | +0.004 | -0.007 to +0.014 | $+283.73 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3622 | 45.1% | 38.6% | +0.065 | +0.051 to +0.080 | $+2360.65 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1440 | 64.0% | 50.7% | +0.133 | +0.109 to +0.157 | $+1916.29 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2096 -> **model is sharper**

## 3:30 left (7932 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7868 | 65.7% | 64.2% | +0.015 | +0.006 to +0.025 | $+1217.40 | PASSES |
| Lean (bet the side BTC is on now) | 7883 | 72.5% | 71.7% | +0.008 | -0.002 to +0.018 | $+632.05 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4449 | 38.2% | 33.4% | +0.048 | +0.036 to +0.061 | $+2145.09 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 903 | 62.3% | 51.0% | +0.114 | +0.083 to +0.145 | $+1027.91 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1886 -> **model is sharper**

## 3:00 left (8180 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8080 | 65.9% | 63.5% | +0.024 | +0.015 to +0.033 | $+1940.74 | PASSES |
| Lean (bet the side BTC is on now) | 8094 | 75.7% | 74.9% | +0.008 | -0.001 to +0.017 | $+668.78 | NO EDGE |
| Edge (model beats the ask by 3c+) | 5035 | 32.3% | 28.5% | +0.038 | +0.028 to +0.049 | $+1935.60 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 290 | 85.5% | 72.2% | +0.133 | +0.093 to +0.174 | $+386.44 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1684 -> **model is sharper**

## 2:00 left (9160 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8591 | 61.7% | 59.2% | +0.025 | +0.017 to +0.032 | $+2124.05 | PASSES |
| Lean (bet the side BTC is on now) | 8467 | 81.7% | 79.6% | +0.021 | +0.013 to +0.028 | $+1741.84 | PASSES |
| Edge (model beats the ask by 3c+) | 6837 | 22.5% | 20.1% | +0.024 | +0.016 to +0.032 | $+1665.92 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 272 | 90.8% | 72.2% | +0.187 | +0.152 to +0.221 | $+507.34 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1303 vs market 0.1310 -> **model is sharper**

## 1:00 left (9187 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6952 | 50.4% | 47.2% | +0.032 | +0.025 to +0.039 | $+2219.41 | PASSES |
| Lean (bet the side BTC is on now) | 5830 | 86.6% | 81.4% | +0.051 | +0.043 to +0.060 | $+2993.77 | PASSES |
| Edge (model beats the ask by 3c+) | 8094 | 14.7% | 11.9% | +0.028 | +0.022 to +0.033 | $+2248.05 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0840 vs market 0.0901 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9624, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9622, bias $-1.36, sd $31.14 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 10185 | 5259 | 55% | 57% |
| 60%-70% | 9217 | 5668 | 65% | 71% |
| 70%-80% | 7431 | 5130 | 75% | 83% |
| 80%-90% | 15031 | 7060 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9610 | 41695 | 0.1531 | 0.1568 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9658 (9610 with decision logging, v16+)
- Markets with a signal: 2664
- Alerts attempted: 1247 · delivered: 1211 · delivery failed: 36
- Simulated fills (quote available, size not verified): 312
- Expired alerts: 899 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1075 markets, would have won 749, +1083.87 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 455 markets, would have won 367, +1247.74 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1153/1211 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 10130 · valid comparisons: 9179
- Missing/untrusted: 200 sampling gaps (>6s hole or <20 samples), 713 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.61, typical gap $14.18, worst $559.71
- Coinbase would have named the wrong winner: 185/9179 (2.0%)
- Rounds settling within $10 of the target: 1193, wrong winner 174 (15%)
- Rounds settling within $25 of the target: 2846, wrong winner 181 (6%)
- Rounds settling within $50 of the target: 4917, wrong winner 181 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1209 (goal: 300)
- Simulated paper trades: 311 · no-trade (expired/unconfirmed): 898
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 129/311 = 41% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -356.71 at $10 a trade · max drawdown: -404.84

## Ticket speed (measured, not assumed)

- Tickets: 1247
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 614)
- Decision -> Discord accepted: median 1613 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 627/1209 | 582 | 0 | +670.33 |
| 10s | 548/1209 | 661 | 0 | +481.07 |
| 20s | 417/1209 | 792 | 0 | -7.37 |
| 30s | 311/1209 | 898 | 0 | -356.71 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 922 · loops: 1521014 · loops over 5s: 98 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

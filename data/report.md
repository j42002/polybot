# polybot report

Updated 2026-12-25 15:55 UTC | 39379 checkpoints logged | 35979 graded | 8004 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7956 settled rounds observed · 1091 alerts (1067 delivered) · **272 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 156/7595 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 789
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1576 on 7956 rounds -> model sharper
3. **Simulated profit after fees:** -284.62 on 272 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.46 to +0.37
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 272 trades at the live 0.11 coefficient -307.77 · zero fee -138.20. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 533/1067 · 10s 465/1067 · 20s 371/1067 · 30s 272/1067
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 763 runs, stalls over 5s 78/1258730 loops, longest BTC price gap 1162.7s · checks with no market quote 3286/39107 (book fallback used 13639) · bad close samples 173 · undelivered alerts 24 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 272/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 272/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 657/1066 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 272 tickets at every delay (right 114/272): 5s -373.36 · 10s -379.74 · 20s -372.57 · 30s -284.62. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 261, of which right 178/261. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6583 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6537 | 66.0% | 65.3% | +0.007 | -0.004 to +0.018 | $+443.18 | NO EDGE |
| Lean (bet the side BTC is on now) | 6546 | 67.9% | 67.5% | +0.004 | -0.007 to +0.015 | $+252.49 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3236 | 45.3% | 38.6% | +0.067 | +0.052 to +0.082 | $+2166.73 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1290 | 64.0% | 50.7% | +0.133 | +0.107 to +0.159 | $+1713.32 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2098 -> **model is sharper**

## 3:30 left (6980 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6919 | 66.0% | 64.3% | +0.017 | +0.007 to +0.027 | $+1162.66 | PASSES |
| Lean (bet the side BTC is on now) | 6932 | 72.6% | 71.8% | +0.008 | -0.002 to +0.018 | $+545.95 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3955 | 38.2% | 33.2% | +0.051 | +0.037 to +0.064 | $+2002.93 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 775 | 63.1% | 50.9% | +0.122 | +0.089 to +0.156 | $+948.79 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1885 -> **model is sharper**

## 3:00 left (7142 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7049 | 66.2% | 63.5% | +0.026 | +0.017 to +0.036 | $+1863.60 | PASSES |
| Lean (bet the side BTC is on now) | 7065 | 75.7% | 75.1% | +0.006 | -0.003 to +0.016 | $+455.05 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4412 | 32.3% | 28.3% | +0.040 | +0.028 to +0.051 | $+1756.93 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 255 | 85.5% | 72.2% | +0.133 | +0.089 to +0.177 | $+339.17 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1684 -> **model is sharper**

## 2:00 left (7676 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7199 | 62.0% | 59.4% | +0.026 | +0.017 to +0.034 | $+1848.05 | PASSES |
| Lean (bet the side BTC is on now) | 7098 | 82.1% | 79.8% | +0.023 | +0.014 to +0.031 | $+1622.31 | PASSES |
| Edge (model beats the ask by 3c+) | 5721 | 22.1% | 19.9% | +0.022 | +0.013 to +0.030 | $+1244.09 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 215 | 90.7% | 72.4% | +0.183 | +0.144 to +0.223 | $+393.98 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1297 -> **model is sharper**

## 1:00 left (7598 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5726 | 50.0% | 46.9% | +0.031 | +0.023 to +0.039 | $+1751.96 | PASSES |
| Lean (bet the side BTC is on now) | 4786 | 86.8% | 81.8% | +0.050 | +0.041 to +0.059 | $+2393.99 | PASSES |
| Edge (model beats the ask by 3c+) | 6681 | 14.8% | 11.9% | +0.029 | +0.023 to +0.035 | $+1934.19 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0828 vs market 0.0892 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7970, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=7968, bias $-1.48, sd $33.43 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8799 | 4504 | 55% | 57% |
| 60%-70% | 7989 | 4888 | 65% | 71% |
| 70%-80% | 6361 | 4349 | 75% | 83% |
| 80%-90% | 12819 | 5923 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7956 | 35799 | 0.1536 | 0.1576 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8004 (7956 with decision logging, v16+)
- Markets with a signal: 2324
- Alerts attempted: 1091 · delivered: 1067 · delivery failed: 24
- Simulated fills (quote available, size not verified): 272
- Expired alerts: 795 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 928 markets, would have won 640, +892.07 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 407 markets, would have won 326, +1107.90 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 7 markets, would have won 3, -5.16 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 50 markets, would have won 40, +82.17 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1012/1067 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8384 · valid comparisons: 7595
- Missing/untrusted: 173 sampling gaps (>6s hole or <20 samples), 578 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.81, typical gap $15.52, worst $559.71
- Coinbase would have named the wrong winner: 156/7595 (2.1%)
- Rounds settling within $10 of the target: 896, wrong winner 145 (16%)
- Rounds settling within $25 of the target: 2230, wrong winner 152 (7%)
- Rounds settling within $50 of the target: 3904, wrong winner 152 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1066 (goal: 300)
- Simulated paper trades: 272 · no-trade (expired/unconfirmed): 794
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 114/272 = 42% vs break-even 45.5% (price paid + fee)
- Paper P&L after fees: -284.62 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1091
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1615 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 533/1066 | 533 | 0 | +624.84 |
| 10s | 465/1066 | 601 | 0 | +456.33 |
| 20s | 371/1066 | 695 | 0 | +24.30 |
| 30s | 272/1066 | 794 | 0 | -284.62 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 763 · loops: 1258730 · loops over 5s: 78 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

# polybot report

Updated 2026-12-21 19:38 UTC | 34475 checkpoints logged | 31673 graded | 7009 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6961 settled rounds observed · 928 alerts (909 delivered) · **237 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 146/6646 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 671
2. **Model vs market accuracy (Brier, lower is better):** model 0.1540 vs market 0.1577 on 6961 rounds -> model sharper
3. **Simulated profit after fees:** -240.60 on 237 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.53 to +0.50
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 237 trades at the live 0.11 coefficient -260.92 · zero fee -112.02. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 445/909 · 10s 395/909 · 20s 332/909 · 30s 237/909
5. **Max drawdown:** -295.87
6. **Loop health and missing data:** 666 runs, stalls over 5s 65/1098717 loops, longest BTC price gap 1162.7s · checks with no market quote 2691/34203 (book fallback used 11781) · bad close samples 153 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 237/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 237/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 560/908 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 237 tickets at every delay (right 100/237): 5s -336.77 · 10s -342.43 · 20s -328.55 · 30s -240.60. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 208, of which right 142/208. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5830 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5784 | 66.0% | 65.4% | +0.005 | -0.006 to +0.017 | $+315.69 | NO EDGE |
| Lean (bet the side BTC is on now) | 5793 | 67.9% | 67.6% | +0.003 | -0.009 to +0.014 | $+148.82 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2871 | 44.7% | 38.2% | +0.064 | +0.048 to +0.081 | $+1846.58 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1121 | 63.6% | 50.6% | +0.130 | +0.102 to +0.157 | $+1455.52 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2097 -> **model is sharper**

## 3:30 left (6174 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6114 | 65.9% | 64.4% | +0.014 | +0.004 to +0.025 | $+882.88 | PASSES |
| Lean (bet the side BTC is on now) | 6127 | 72.6% | 71.9% | +0.007 | -0.004 to +0.018 | $+441.00 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3497 | 37.5% | 32.9% | +0.047 | +0.033 to +0.061 | $+1640.60 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 672 | 63.2% | 51.0% | +0.122 | +0.087 to +0.158 | $+822.08 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1845 vs market 0.1885 -> **model is sharper**

## 3:00 left (6294 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6206 | 66.0% | 63.6% | +0.024 | +0.014 to +0.034 | $+1493.23 | PASSES |
| Lean (bet the side BTC is on now) | 6221 | 75.8% | 75.2% | +0.006 | -0.004 to +0.016 | $+386.80 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3943 | 31.9% | 28.2% | +0.037 | +0.025 to +0.049 | $+1460.17 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 224 | 83.9% | 72.2% | +0.117 | +0.068 to +0.165 | $+261.72 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1684 -> **model is sharper**

## 2:00 left (6724 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6290 | 62.1% | 59.5% | +0.026 | +0.017 to +0.034 | $+1605.40 | PASSES |
| Lean (bet the side BTC is on now) | 6205 | 82.2% | 80.0% | +0.022 | +0.013 to +0.031 | $+1391.51 | PASSES |
| Edge (model beats the ask by 3c+) | 5017 | 21.8% | 19.8% | +0.020 | +0.011 to +0.029 | $+1008.17 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 196 | 90.8% | 72.5% | +0.183 | +0.142 to +0.224 | $+359.08 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1292 -> **model is sharper**

## 1:00 left (6651 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4990 | 49.7% | 46.6% | +0.031 | +0.022 to +0.039 | $+1539.42 | PASSES |
| Lean (bet the side BTC is on now) | 4164 | 86.6% | 81.6% | +0.050 | +0.040 to +0.060 | $+2088.65 | PASSES |
| Edge (model beats the ask by 3c+) | 5849 | 15.0% | 11.9% | +0.031 | +0.024 to +0.037 | $+1789.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0828 vs market 0.0898 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6975, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6973, bias $-1.45, sd $35.00 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7718 | 3956 | 55% | 57% |
| 60%-70% | 7059 | 4302 | 65% | 70% |
| 70%-80% | 5626 | 3841 | 75% | 83% |
| 80%-90% | 11259 | 5192 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6961 | 31493 | 0.154 | 0.1577 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7009 (6961 with decision logging, v16+)
- Markets with a signal: 2022
- Alerts attempted: 928 · delivered: 909 · delivery failed: 19
- Simulated fills (quote available, size not verified): 237
- Expired alerts: 672 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 824 markets, would have won 565, +768.12 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 369 markets, would have won 294, +978.52 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 39 markets, would have won 29, +43.97 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 858/909 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7317 · valid comparisons: 6646
- Missing/untrusted: 153 sampling gaps (>6s hole or <20 samples), 480 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.82, typical gap $16.55, worst $559.71
- Coinbase would have named the wrong winner: 146/6646 (2.2%)
- Rounds settling within $10 of the target: 784, wrong winner 135 (17%)
- Rounds settling within $25 of the target: 1927, wrong winner 142 (7%)
- Rounds settling within $50 of the target: 3370, wrong winner 142 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 908 (goal: 300)
- Simulated paper trades: 237 · no-trade (expired/unconfirmed): 671
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 100/237 = 42% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -240.60 at $10 a trade · max drawdown: -295.87

## Ticket speed (measured, not assumed)

- Tickets: 928
- Coinbase trade -> we received it: median 997 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 614)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 445/908 | 463 | 0 | +497.08 |
| 10s | 395/908 | 513 | 0 | +387.94 |
| 20s | 332/908 | 576 | 0 | +92.08 |
| 30s | 237/908 | 671 | 0 | -240.60 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 666 · loops: 1098717 · loops over 5s: 65 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

# polybot report

Updated 2026-12-21 18:40 UTC | 34423 checkpoints logged | 31622 graded | 6998 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6950 settled rounds observed · 926 alerts (907 delivered) · **235 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 146/6636 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 670
2. **Model vs market accuracy (Brier, lower is better):** model 0.1540 vs market 0.1577 on 6950 rounds -> model sharper
3. **Simulated profit after fees:** -237.19 on 235 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.53 to +0.52
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 235 trades at the live 0.11 coefficient -257.35 · zero fee -109.56. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 444/907 · 10s 394/907 · 20s 331/907 · 30s 236/907
5. **Max drawdown:** -285.32
6. **Loop health and missing data:** 665 runs, stalls over 5s 65/1097067 loops, longest BTC price gap 1162.7s · checks with no market quote 2687/34151 (book fallback used 11758) · bad close samples 153 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 235/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 235/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 559/905 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 235 tickets at every delay (right 99/235): 5s -331.03 · 10s -336.71 · 20s -322.83 · 30s -237.19. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 208, of which right 142/208. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5820 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5774 | 66.0% | 65.4% | +0.006 | -0.006 to +0.017 | $+319.90 | NO EDGE |
| Lean (bet the side BTC is on now) | 5783 | 67.9% | 67.6% | +0.003 | -0.009 to +0.014 | $+146.92 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2866 | 44.7% | 38.2% | +0.065 | +0.048 to +0.081 | $+1856.94 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1119 | 63.6% | 50.6% | +0.130 | +0.102 to +0.158 | $+1456.39 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2097 -> **model is sharper**

## 3:30 left (6164 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6104 | 65.9% | 64.4% | +0.015 | +0.004 to +0.026 | $+900.72 | PASSES |
| Lean (bet the side BTC is on now) | 6117 | 72.6% | 71.9% | +0.007 | -0.003 to +0.018 | $+451.71 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3489 | 37.6% | 32.9% | +0.047 | +0.033 to +0.061 | $+1645.80 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 670 | 63.4% | 51.0% | +0.124 | +0.088 to +0.159 | $+830.33 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1845 vs market 0.1884 -> **model is sharper**

## 3:00 left (6284 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6196 | 66.0% | 63.6% | +0.024 | +0.014 to +0.034 | $+1497.61 | PASSES |
| Lean (bet the side BTC is on now) | 6211 | 75.8% | 75.2% | +0.006 | -0.004 to +0.016 | $+390.77 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3936 | 31.8% | 28.1% | +0.037 | +0.025 to +0.049 | $+1459.62 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 224 | 83.9% | 72.2% | +0.117 | +0.068 to +0.165 | $+261.72 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1683 -> **model is sharper**

## 2:00 left (6714 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6280 | 62.0% | 59.5% | +0.025 | +0.017 to +0.034 | $+1600.52 | PASSES |
| Lean (bet the side BTC is on now) | 6195 | 82.2% | 80.0% | +0.022 | +0.013 to +0.031 | $+1386.64 | PASSES |
| Edge (model beats the ask by 3c+) | 5011 | 21.9% | 19.8% | +0.020 | +0.011 to +0.030 | $+1023.04 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 195 | 91.3% | 72.5% | +0.188 | +0.148 to +0.228 | $+366.47 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1288 vs market 0.1292 -> **model is sharper**

## 1:00 left (6640 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4982 | 49.7% | 46.6% | +0.031 | +0.022 to +0.039 | $+1533.24 | PASSES |
| Lean (bet the side BTC is on now) | 4158 | 86.6% | 81.6% | +0.050 | +0.040 to +0.060 | $+2077.44 | PASSES |
| Edge (model beats the ask by 3c+) | 5839 | 15.0% | 11.9% | +0.030 | +0.024 to +0.037 | $+1777.74 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0828 vs market 0.0896 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6964, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6962, bias $-1.46, sd $35.02 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7701 | 3948 | 55% | 57% |
| 60%-70% | 7045 | 4295 | 65% | 70% |
| 70%-80% | 5620 | 3835 | 75% | 83% |
| 80%-90% | 11245 | 5184 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6950 | 31442 | 0.154 | 0.1577 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6998 (6950 with decision logging, v16+)
- Markets with a signal: 2018
- Alerts attempted: 926 · delivered: 907 · delivery failed: 19
- Simulated fills (quote available, size not verified): 236
- Expired alerts: 671 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 822 markets, would have won 565, +779.54 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 369 markets, would have won 294, +978.52 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 39 markets, would have won 29, +43.97 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 856/907 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7306 · valid comparisons: 6636
- Missing/untrusted: 153 sampling gaps (>6s hole or <20 samples), 479 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.81, typical gap $16.56, worst $559.71
- Coinbase would have named the wrong winner: 146/6636 (2.2%)
- Rounds settling within $10 of the target: 783, wrong winner 135 (17%)
- Rounds settling within $25 of the target: 1924, wrong winner 142 (7%)
- Rounds settling within $50 of the target: 3362, wrong winner 142 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 905 (goal: 300)
- Simulated paper trades: 235 · no-trade (expired/unconfirmed): 670
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 99/235 = 42% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -237.19 at $10 a trade · max drawdown: -285.32

## Ticket speed (measured, not assumed)

- Tickets: 926
- Coinbase trade -> we received it: median 997 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 614)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 443/905 | 462 | 0 | +502.82 |
| 10s | 393/905 | 512 | 0 | +393.66 |
| 20s | 330/905 | 575 | 0 | +97.80 |
| 30s | 235/905 | 670 | 0 | -237.19 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 665 · loops: 1097067 · loops over 5s: 65 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

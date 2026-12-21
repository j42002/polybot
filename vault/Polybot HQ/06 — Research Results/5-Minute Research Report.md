---
polybot_auto: true
updated: 2026-12-21 18:02 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-21 17:43 UTC | 34369 checkpoints logged | 31570 graded | 6987 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6939 settled rounds observed · 924 alerts (905 delivered) · **235 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 146/6626 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 669
2. **Model vs market accuracy (Brier, lower is better):** model 0.1540 vs market 0.1577 on 6939 rounds -> model sharper
3. **Simulated profit after fees:** -237.19 on 235 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.53 to +0.52
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 235 trades at the live 0.11 coefficient -257.35 · zero fee -109.56. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 443/905 · 10s 393/905 · 20s 330/905 · 30s 235/905
5. **Max drawdown:** -285.32
6. **Loop health and missing data:** 664 runs, stalls over 5s 65/1095417 loops, longest BTC price gap 1162.7s · checks with no market quote 2687/34097 (book fallback used 11734) · bad close samples 152 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 235/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 235/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 558/904 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 235 tickets at every delay (right 99/235): 5s -331.03 · 10s -336.71 · 20s -322.83 · 30s -237.19. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 208, of which right 142/208. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5810 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5764 | 66.0% | 65.4% | +0.005 | -0.006 to +0.017 | $+313.12 | NO EDGE |
| Lean (bet the side BTC is on now) | 5773 | 67.9% | 67.6% | +0.003 | -0.009 to +0.014 | $+150.65 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2864 | 44.7% | 38.2% | +0.065 | +0.048 to +0.081 | $+1848.40 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1117 | 63.6% | 50.6% | +0.130 | +0.102 to +0.157 | $+1447.85 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2097 -> **model is sharper**

## 3:30 left (6153 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6093 | 65.9% | 64.4% | +0.015 | +0.004 to +0.026 | $+892.56 | PASSES |
| Lean (bet the side BTC is on now) | 6106 | 72.6% | 71.9% | +0.007 | -0.003 to +0.018 | $+450.56 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3484 | 37.6% | 32.9% | +0.047 | +0.033 to +0.061 | $+1653.62 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 669 | 63.4% | 51.0% | +0.123 | +0.088 to +0.159 | $+825.27 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1884 -> **model is sharper**

## 3:00 left (6273 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6185 | 66.0% | 63.6% | +0.024 | +0.014 to +0.034 | $+1479.90 | PASSES |
| Lean (bet the side BTC is on now) | 6200 | 75.8% | 75.2% | +0.006 | -0.004 to +0.016 | $+372.04 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3928 | 31.8% | 28.1% | +0.037 | +0.025 to +0.049 | $+1456.57 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 224 | 83.9% | 72.2% | +0.117 | +0.068 to +0.165 | $+261.72 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1683 -> **model is sharper**

## 2:00 left (6704 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6270 | 62.0% | 59.5% | +0.025 | +0.017 to +0.034 | $+1595.84 | PASSES |
| Lean (bet the side BTC is on now) | 6185 | 82.2% | 80.0% | +0.022 | +0.013 to +0.031 | $+1377.02 | PASSES |
| Edge (model beats the ask by 3c+) | 5001 | 21.8% | 19.8% | +0.020 | +0.011 to +0.030 | $+1015.19 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 194 | 91.2% | 72.5% | +0.187 | +0.147 to +0.228 | $+363.67 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1288 vs market 0.1292 -> **model is sharper**

## 1:00 left (6630 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4973 | 49.7% | 46.6% | +0.031 | +0.022 to +0.040 | $+1541.20 | PASSES |
| Lean (bet the side BTC is on now) | 4150 | 86.6% | 81.6% | +0.050 | +0.040 to +0.060 | $+2073.28 | PASSES |
| Edge (model beats the ask by 3c+) | 5829 | 14.9% | 11.9% | +0.030 | +0.024 to +0.037 | $+1762.14 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0828 vs market 0.0896 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6953, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6951, bias $-1.46, sd $35.05 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7688 | 3941 | 55% | 57% |
| 60%-70% | 7030 | 4287 | 65% | 70% |
| 70%-80% | 5613 | 3830 | 75% | 83% |
| 80%-90% | 11228 | 5176 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6939 | 31390 | 0.154 | 0.1577 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6987 (6939 with decision logging, v16+)
- Markets with a signal: 2014
- Alerts attempted: 924 · delivered: 905 · delivery failed: 19
- Simulated fills (quote available, size not verified): 235
- Expired alerts: 670 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 821 markets, would have won 564, +774.47 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 368 markets, would have won 293, +975.72 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 38 markets, would have won 28, +40.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 854/905 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7295 · valid comparisons: 6626
- Missing/untrusted: 152 sampling gaps (>6s hole or <20 samples), 479 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.81, typical gap $16.58, worst $559.71
- Coinbase would have named the wrong winner: 146/6626 (2.2%)
- Rounds settling within $10 of the target: 780, wrong winner 135 (17%)
- Rounds settling within $25 of the target: 1919, wrong winner 142 (7%)
- Rounds settling within $50 of the target: 3355, wrong winner 142 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 904 (goal: 300)
- Simulated paper trades: 235 · no-trade (expired/unconfirmed): 669
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 99/235 = 42% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -237.19 at $10 a trade · max drawdown: -285.32

## Ticket speed (measured, not assumed)

- Tickets: 924
- Coinbase trade -> we received it: median 998 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 614)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 443/904 | 461 | 0 | +502.82 |
| 10s | 393/904 | 511 | 0 | +393.66 |
| 20s | 330/904 | 574 | 0 | +97.80 |
| 30s | 235/904 | 669 | 0 | -237.19 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 664 · loops: 1095417 · loops over 5s: 65 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

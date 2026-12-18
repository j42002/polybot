# polybot report

Updated 2026-12-18 20:43 UTC | 30668 checkpoints logged | 28728 graded | 6240 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6192 settled rounds observed · 836 alerts (820 delivered) · **216 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 127/5911 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 593
2. **Model vs market accuracy (Brier, lower is better):** model 0.1540 vs market 0.1577 on 6192 rounds -> model sharper
3. **Simulated profit after fees:** -183.79 on 216 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.43 to +0.73
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 216 trades at the live 0.11 coefficient -202.42 · zero fee -65.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 409/820 · 10s 369/820 · 20s 310/820 · 30s 216/820
5. **Max drawdown:** -246.35
6. **Loop health and missing data:** 592 runs, stalls over 5s 59/976642 loops, longest BTC price gap 21.8s · checks with no market quote 1831/30396 (book fallback used 11018) · bad close samples 125 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 216/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 216/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 505/819 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 216 tickets at every delay (right 93/216): 5s -251.81 · 10s -259.38 · 20s -252.92 · 30s -183.79. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 193, of which right 135/193. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5388 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5348 | 66.0% | 65.7% | +0.003 | -0.009 to +0.015 | $+159.34 | NO EDGE |
| Lean (bet the side BTC is on now) | 5351 | 68.1% | 67.9% | +0.002 | -0.010 to +0.014 | $+94.81 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2631 | 44.2% | 37.9% | +0.063 | +0.046 to +0.080 | $+1648.88 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1001 | 63.7% | 50.6% | +0.131 | +0.102 to +0.161 | $+1314.58 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2034 vs market 0.2090 -> **model is sharper**

## 3:30 left (5684 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5631 | 65.9% | 64.6% | +0.013 | +0.002 to +0.025 | $+748.74 | PASSES |
| Lean (bet the side BTC is on now) | 5637 | 72.7% | 72.0% | +0.006 | -0.005 to +0.018 | $+358.16 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3221 | 36.9% | 32.4% | +0.045 | +0.031 to +0.060 | $+1456.58 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 607 | 62.9% | 51.0% | +0.120 | +0.082 to +0.157 | $+726.33 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1878 -> **model is sharper**

## 3:00 left (5769 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5688 | 66.2% | 63.7% | +0.025 | +0.015 to +0.036 | $+1446.72 | PASSES |
| Lean (bet the side BTC is on now) | 5696 | 75.8% | 75.4% | +0.004 | -0.006 to +0.015 | $+240.04 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3614 | 31.6% | 27.8% | +0.038 | +0.025 to +0.051 | $+1375.27 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 209 | 84.2% | 72.3% | +0.119 | +0.069 to +0.169 | $+248.98 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1657 vs market 0.1682 -> **model is sharper**

## 2:00 left (5973 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5575 | 61.9% | 59.5% | +0.023 | +0.014 to +0.033 | $+1306.87 | PASSES |
| Lean (bet the side BTC is on now) | 5485 | 82.5% | 80.2% | +0.022 | +0.013 to +0.032 | $+1223.13 | PASSES |
| Edge (model beats the ask by 3c+) | 4477 | 21.3% | 19.4% | +0.019 | +0.010 to +0.029 | $+860.42 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 159 | 91.8% | 72.9% | +0.190 | +0.146 to +0.233 | $+301.48 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1278 vs market 0.1282 -> **model is sharper**

## 1:00 left (5914 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4405 | 49.2% | 46.3% | +0.029 | +0.020 to +0.038 | $+1267.99 | PASSES |
| Lean (bet the side BTC is on now) | 3654 | 86.8% | 81.9% | +0.049 | +0.038 to +0.060 | $+1788.31 | PASSES |
| Edge (model beats the ask by 3c+) | 5208 | 14.8% | 11.8% | +0.030 | +0.023 to +0.037 | $+1571.87 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0814 vs market 0.0887 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6206, bias $-0.01, sd $0.21 (set BASIS_SD near 0)
- spot at open: n=6205, bias $-2.54, sd $31.85 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6965 | 3567 | 55% | 57% |
| 60%-70% | 6450 | 3901 | 65% | 70% |
| 70%-80% | 5121 | 3470 | 75% | 83% |
| 80%-90% | 10181 | 4659 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6192 | 28548 | 0.154 | 0.1577 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6240 (6192 with decision logging, v16+)
- Markets with a signal: 1803
- Alerts attempted: 836 · delivered: 820 · delivery failed: 16
- Simulated fills (quote available, size not verified): 216
- Expired alerts: 604 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 744 markets, would have won 511, +709.52 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 313 markets, would have won 251, +853.31 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 769/820 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6504 · valid comparisons: 5911
- Missing/untrusted: 125 sampling gaps (>6s hole or <20 samples), 430 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.68, typical gap $7.08, worst $359.05
- Coinbase would have named the wrong winner: 127/5911 (2.1%)
- Rounds settling within $10 of the target: 662, wrong winner 121 (18%)
- Rounds settling within $25 of the target: 1631, wrong winner 127 (8%)
- Rounds settling within $50 of the target: 2889, wrong winner 127 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 819 (goal: 300)
- Simulated paper trades: 216 · no-trade (expired/unconfirmed): 603
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 93/216 = 43% vs break-even 44.7% (price paid + fee)
- Paper P&L after fees: -183.79 at $10 a trade · max drawdown: -246.35

## Ticket speed (measured, not assumed)

- Tickets: 836
- Coinbase trade -> we received it: median 992 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 385)
- Decision -> Discord accepted: median 1620 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 409/819 | 410 | 0 | +592.89 |
| 10s | 369/819 | 450 | 0 | +483.66 |
| 20s | 310/819 | 509 | 0 | +178.33 |
| 30s | 216/819 | 603 | 0 | -183.79 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 592 · loops: 976642 · loops over 5s: 59 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

# polybot report

Updated 2026-12-21 01:58 UTC | 33532 checkpoints logged | 30836 graded | 6812 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6764 settled rounds observed · 901 alerts (882 delivered) · **230 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 143/6459 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 660
2. **Model vs market accuracy (Brier, lower is better):** model 0.1537 vs market 0.1572 on 6764 rounds -> model sharper
3. **Simulated profit after fees:** -214.99 on 230 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.48 to +0.62
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 230 trades at the live 0.11 coefficient -234.79 · zero fee -89.64. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 435/882 · 10s 388/882 · 20s 325/882 · 30s 230/882
5. **Max drawdown:** -272.47
6. **Loop health and missing data:** 648 runs, stalls over 5s 65/1069017 loops, longest BTC price gap 1162.7s · checks with no market quote 2565/33260 (book fallback used 11482) · bad close samples 150 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 230/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 230/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 545/881 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 230 tickets at every delay (right 97/230): 5s -308.85 · 10s -314.49 · 20s -300.63 · 30s -214.99. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 205, of which right 141/205. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5684 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5639 | 65.9% | 65.5% | +0.004 | -0.008 to +0.016 | $+211.20 | NO EDGE |
| Lean (bet the side BTC is on now) | 5647 | 68.0% | 67.7% | +0.003 | -0.009 to +0.015 | $+153.51 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2798 | 44.5% | 38.1% | +0.064 | +0.047 to +0.080 | $+1780.95 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1087 | 63.7% | 50.6% | +0.131 | +0.103 to +0.159 | $+1423.32 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2094 -> **model is sharper**

## 3:30 left (6020 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5960 | 65.9% | 64.5% | +0.014 | +0.003 to +0.025 | $+842.96 | PASSES |
| Lean (bet the side BTC is on now) | 5973 | 72.7% | 71.9% | +0.008 | -0.003 to +0.019 | $+471.80 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3408 | 37.5% | 32.8% | +0.047 | +0.033 to +0.061 | $+1589.12 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 653 | 63.7% | 51.1% | +0.126 | +0.090 to +0.162 | $+820.19 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1842 vs market 0.1881 -> **model is sharper**

## 3:00 left (6134 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6047 | 66.0% | 63.6% | +0.024 | +0.014 to +0.034 | $+1465.39 | PASSES |
| Lean (bet the side BTC is on now) | 6061 | 75.8% | 75.3% | +0.005 | -0.005 to +0.015 | $+314.24 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3845 | 31.7% | 28.0% | +0.037 | +0.024 to +0.049 | $+1418.08 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 219 | 84.5% | 72.2% | +0.123 | +0.074 to +0.171 | $+268.37 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1681 -> **model is sharper**

## 2:00 left (6534 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6107 | 62.0% | 59.5% | +0.025 | +0.016 to +0.034 | $+1555.13 | PASSES |
| Lean (bet the side BTC is on now) | 6022 | 82.3% | 80.0% | +0.023 | +0.014 to +0.032 | $+1380.08 | PASSES |
| Edge (model beats the ask by 3c+) | 4892 | 21.7% | 19.8% | +0.020 | +0.011 to +0.029 | $+974.71 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 188 | 91.5% | 72.7% | +0.188 | +0.148 to +0.229 | $+354.06 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1281 vs market 0.1284 -> **model is sharper**

## 1:00 left (6464 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4844 | 49.6% | 46.6% | +0.030 | +0.021 to +0.038 | $+1444.34 | PASSES |
| Lean (bet the side BTC is on now) | 4044 | 86.6% | 81.6% | +0.050 | +0.040 to +0.060 | $+2026.20 | PASSES |
| Edge (model beats the ask by 3c+) | 5683 | 14.8% | 11.9% | +0.029 | +0.022 to +0.036 | $+1654.63 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0826 vs market 0.0887 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6778, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6776, bias $-1.46, sd $35.38 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7504 | 3846 | 55% | 57% |
| 60%-70% | 6859 | 4176 | 65% | 70% |
| 70%-80% | 5475 | 3732 | 75% | 83% |
| 80%-90% | 10987 | 5052 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6764 | 30656 | 0.1537 | 0.1572 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6812 (6764 with decision logging, v16+)
- Markets with a signal: 1961
- Alerts attempted: 901 · delivered: 882 · delivery failed: 19
- Simulated fills (quote available, size not verified): 230
- Expired alerts: 652 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 799 markets, would have won 551, +774.36 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 356 markets, would have won 285, +963.13 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 38 markets, would have won 28, +40.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 831/882 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7119 · valid comparisons: 6459
- Missing/untrusted: 150 sampling gaps (>6s hole or <20 samples), 472 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.83, typical gap $16.79, worst $559.71
- Coinbase would have named the wrong winner: 143/6459 (2.2%)
- Rounds settling within $10 of the target: 760, wrong winner 132 (17%)
- Rounds settling within $25 of the target: 1862, wrong winner 139 (7%)
- Rounds settling within $50 of the target: 3257, wrong winner 139 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 881 (goal: 300)
- Simulated paper trades: 230 · no-trade (expired/unconfirmed): 651
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 97/230 = 42% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -214.99 at $10 a trade · max drawdown: -272.47

## Ticket speed (measured, not assumed)

- Tickets: 901
- Coinbase trade -> we received it: median 994 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 67 ms (worst 385)
- Decision -> Discord accepted: median 1620 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 435/881 | 446 | 0 | +530.98 |
| 10s | 388/881 | 493 | 0 | +415.88 |
| 20s | 325/881 | 556 | 0 | +120.00 |
| 30s | 230/881 | 651 | 0 | -214.99 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 648 · loops: 1069017 · loops over 5s: 65 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

# polybot report

Updated 2026-12-24 09:28 UTC | 37706 checkpoints logged | 34374 graded | 7662 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7614 settled rounds observed · 1025 alerts (1003 delivered) · **258 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 153/7270 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 762
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1574 on 7614 rounds -> model sharper
3. **Simulated profit after fees:** -342.30 on 258 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.77 to +0.12
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 258 trades at the live 0.11 coefficient -364.39 · zero fee -202.64. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 496/1003 · 10s 431/1003 · 20s 355/1003 · 30s 258/1003
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 731 runs, stalls over 5s 72/1205944 loops, longest BTC price gap 1162.7s · checks with no market quote 3220/37434 (book fallback used 12873) · bad close samples 167 · undelivered alerts 22 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 258/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 258/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 610/1002 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 258 tickets at every delay (right 105/258): 5s -442.38 · 10s -448.78 · 20s -430.25 · 30s -342.30. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 238, of which right 161/238. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6276 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6230 | 66.0% | 65.3% | +0.006 | -0.005 to +0.018 | $+401.14 | NO EDGE |
| Lean (bet the side BTC is on now) | 6239 | 67.8% | 67.5% | +0.003 | -0.008 to +0.014 | $+194.56 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3082 | 45.0% | 38.5% | +0.064 | +0.049 to +0.080 | $+1986.49 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1225 | 63.4% | 50.7% | +0.127 | +0.101 to +0.154 | $+1558.20 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2098 -> **model is sharper**

## 3:30 left (6656 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6595 | 65.9% | 64.3% | +0.016 | +0.006 to +0.027 | $+1079.42 | PASSES |
| Lean (bet the side BTC is on now) | 6608 | 72.6% | 71.8% | +0.008 | -0.002 to +0.018 | $+530.57 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3761 | 38.0% | 33.1% | +0.049 | +0.036 to +0.063 | $+1849.27 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 730 | 62.9% | 50.9% | +0.120 | +0.086 to +0.154 | $+874.50 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1842 vs market 0.1887 -> **model is sharper**

## 3:00 left (6815 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6723 | 66.2% | 63.5% | +0.027 | +0.017 to +0.036 | $+1789.68 | PASSES |
| Lean (bet the side BTC is on now) | 6739 | 75.7% | 75.1% | +0.007 | -0.003 to +0.016 | $+442.01 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4227 | 32.2% | 28.3% | +0.038 | +0.026 to +0.050 | $+1608.92 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 247 | 85.4% | 72.3% | +0.132 | +0.087 to +0.176 | $+325.39 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1681 -> **model is sharper**

## 2:00 left (7350 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6890 | 62.0% | 59.4% | +0.025 | +0.017 to +0.034 | $+1744.45 | PASSES |
| Lean (bet the side BTC is on now) | 6798 | 82.2% | 79.8% | +0.024 | +0.015 to +0.032 | $+1599.99 | PASSES |
| Edge (model beats the ask by 3c+) | 5482 | 22.1% | 20.0% | +0.021 | +0.012 to +0.029 | $+1131.36 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 211 | 91.0% | 72.5% | +0.185 | +0.146 to +0.225 | $+390.44 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1294 -> **model is sharper**

## 1:00 left (7277 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5479 | 50.0% | 46.9% | +0.031 | +0.023 to +0.039 | $+1682.09 | PASSES |
| Lean (bet the side BTC is on now) | 4587 | 86.7% | 81.7% | +0.050 | +0.041 to +0.060 | $+2299.61 | PASSES |
| Edge (model beats the ask by 3c+) | 6398 | 14.8% | 11.9% | +0.029 | +0.022 to +0.035 | $+1841.57 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0829 vs market 0.0891 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7628, bias $-0.00, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7626, bias $-1.50, sd $33.87 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8392 | 4302 | 55% | 57% |
| 60%-70% | 7640 | 4676 | 65% | 71% |
| 70%-80% | 6096 | 4171 | 75% | 83% |
| 80%-90% | 12235 | 5658 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7614 | 34194 | 0.1536 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7662 (7614 with decision logging, v16+)
- Markets with a signal: 2209
- Alerts attempted: 1025 · delivered: 1003 · delivery failed: 22
- Simulated fills (quote available, size not verified): 258
- Expired alerts: 745 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 894 markets, would have won 617, +856.73 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 390 markets, would have won 313, +1061.22 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 6 markets, would have won 2, -11.45 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 47 markets, would have won 37, +71.42 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 950/1003 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8032 · valid comparisons: 7270
- Missing/untrusted: 167 sampling gaps (>6s hole or <20 samples), 557 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.80, typical gap $15.85, worst $559.71
- Coinbase would have named the wrong winner: 153/7270 (2.1%)
- Rounds settling within $10 of the target: 866, wrong winner 142 (16%)
- Rounds settling within $25 of the target: 2147, wrong winner 149 (7%)
- Rounds settling within $50 of the target: 3746, wrong winner 149 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1002 (goal: 300)
- Simulated paper trades: 258 · no-trade (expired/unconfirmed): 744
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 105/258 = 41% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -342.30 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1025
- Coinbase trade -> we received it: median 1005 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1620 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 496/1002 | 506 | 0 | +459.47 |
| 10s | 431/1002 | 571 | 0 | +310.80 |
| 20s | 355/1002 | 647 | 0 | -12.44 |
| 30s | 258/1002 | 744 | 0 | -342.30 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 731 · loops: 1205944 · loops over 5s: 72 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

# polybot report

Updated 2026-12-24 21:50 UTC | 38385 checkpoints logged | 34994 graded | 7799 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7751 settled rounds observed · 1057 alerts (1033 delivered) · **264 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 154/7402 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 773
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1573 on 7751 rounds -> model sharper
3. **Simulated profit after fees:** -282.79 on 264 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.51 to +0.37
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 264 trades at the live 0.11 coefficient -305.40 · zero fee -139.86. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 510/1033 · 10s 444/1033 · 20s 361/1033 · 30s 264/1033
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 744 runs, stalls over 5s 78/1227380 loops, longest BTC price gap 1162.7s · checks with no market quote 3277/38113 (book fallback used 13167) · bad close samples 169 · undelivered alerts 24 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 264/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 264/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 635/1032 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 264 tickets at every delay (right 110/264): 5s -374.22 · 10s -380.62 · 20s -370.74 · 30s -282.79. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 246, of which right 168/246. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6388 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6342 | 66.0% | 65.4% | +0.006 | -0.005 to +0.018 | $+408.41 | NO EDGE |
| Lean (bet the side BTC is on now) | 6351 | 67.9% | 67.6% | +0.003 | -0.008 to +0.015 | $+214.25 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3143 | 44.9% | 38.4% | +0.065 | +0.049 to +0.080 | $+2027.93 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1249 | 63.7% | 50.7% | +0.131 | +0.105 to +0.157 | $+1632.93 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2096 -> **model is sharper**

## 3:30 left (6780 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6719 | 66.0% | 64.3% | +0.017 | +0.007 to +0.027 | $+1149.13 | PASSES |
| Lean (bet the side BTC is on now) | 6732 | 72.6% | 71.8% | +0.008 | -0.002 to +0.018 | $+531.01 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3839 | 38.2% | 33.1% | +0.051 | +0.037 to +0.064 | $+1941.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 750 | 63.2% | 50.8% | +0.124 | +0.090 to +0.157 | $+926.47 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1886 -> **model is sharper**

## 3:00 left (6942 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6850 | 66.2% | 63.5% | +0.027 | +0.017 to +0.036 | $+1833.04 | PASSES |
| Lean (bet the side BTC is on now) | 6866 | 75.8% | 75.1% | +0.007 | -0.003 to +0.017 | $+478.84 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4304 | 32.1% | 28.3% | +0.039 | +0.027 to +0.050 | $+1661.12 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 250 | 85.6% | 72.2% | +0.134 | +0.090 to +0.178 | $+335.35 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1657 vs market 0.1680 -> **model is sharper**

## 2:00 left (7479 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7012 | 62.1% | 59.5% | +0.026 | +0.017 to +0.034 | $+1817.01 | PASSES |
| Lean (bet the side BTC is on now) | 6915 | 82.3% | 79.8% | +0.024 | +0.016 to +0.033 | $+1665.12 | PASSES |
| Edge (model beats the ask by 3c+) | 5576 | 22.1% | 19.9% | +0.021 | +0.013 to +0.030 | $+1196.02 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 213 | 91.1% | 72.4% | +0.186 | +0.147 to +0.226 | $+397.11 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1287 vs market 0.1295 -> **model is sharper**

## 1:00 left (7405 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5576 | 50.0% | 47.0% | +0.030 | +0.022 to +0.038 | $+1686.56 | PASSES |
| Lean (bet the side BTC is on now) | 4662 | 86.7% | 81.7% | +0.050 | +0.041 to +0.060 | $+2333.53 | PASSES |
| Edge (model beats the ask by 3c+) | 6512 | 14.8% | 11.9% | +0.029 | +0.023 to +0.035 | $+1880.42 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0828 vs market 0.0891 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7765, bias $-0.00, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7763, bias $-1.48, sd $33.71 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8540 | 4375 | 55% | 57% |
| 60%-70% | 7771 | 4756 | 65% | 71% |
| 70%-80% | 6197 | 4239 | 75% | 83% |
| 80%-90% | 12475 | 5763 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7751 | 34814 | 0.1535 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7799 (7751 with decision logging, v16+)
- Markets with a signal: 2255
- Alerts attempted: 1057 · delivered: 1033 · delivery failed: 24
- Simulated fills (quote available, size not verified): 264
- Expired alerts: 769 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 902 markets, would have won 623, +869.45 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 398 markets, would have won 319, +1085.19 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 6 markets, would have won 2, -11.45 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 48 markets, would have won 38, +74.32 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 980/1033 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8175 · valid comparisons: 7402
- Missing/untrusted: 169 sampling gaps (>6s hole or <20 samples), 566 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.79, typical gap $15.71, worst $559.71
- Coinbase would have named the wrong winner: 154/7402 (2.1%)
- Rounds settling within $10 of the target: 876, wrong winner 143 (16%)
- Rounds settling within $25 of the target: 2180, wrong winner 150 (7%)
- Rounds settling within $50 of the target: 3812, wrong winner 150 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1032 (goal: 300)
- Simulated paper trades: 264 · no-trade (expired/unconfirmed): 768
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 110/264 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -282.79 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1057
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 510/1032 | 522 | 0 | +599.12 |
| 10s | 444/1032 | 588 | 0 | +443.01 |
| 20s | 361/1032 | 671 | 0 | +47.07 |
| 30s | 264/1032 | 768 | 0 | -282.79 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 744 · loops: 1227380 · loops over 5s: 78 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

# polybot report

Updated 2026-12-19 22:23 UTC | 32016 checkpoints logged | 29655 graded | 6510 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6462 settled rounds observed · 855 alerts (839 delivered) · **223 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 138/6170 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 630
2. **Model vs market accuracy (Brier, lower is better):** model 0.1537 vs market 0.1573 on 6462 rounds -> model sharper
3. **Simulated profit after fees:** -171.83 on 223 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.35 to +0.80
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 223 trades at the live 0.11 coefficient -191.08 · zero fee -49.94. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 419/839 · 10s 377/839 · 20s 317/839 · 30s 223/839
5. **Max drawdown:** -263.51
6. **Loop health and missing data:** 619 runs, stalls over 5s 60/1021187 loops, longest BTC price gap 1162.7s · checks with no market quote 2250/31744 (book fallback used 11171) · bad close samples 143 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 223/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 223/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 515/838 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 223 tickets at every delay (right 96/223): 5s -258.29 · 10s -263.86 · 20s -257.47 · 30s -171.83. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 196, of which right 136/196. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5500 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5455 | 66.0% | 65.6% | +0.004 | -0.008 to +0.016 | $+200.10 | NO EDGE |
| Lean (bet the side BTC is on now) | 5463 | 68.0% | 67.9% | +0.002 | -0.010 to +0.014 | $+96.69 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2690 | 44.1% | 37.9% | +0.062 | +0.045 to +0.079 | $+1666.38 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1032 | 63.6% | 50.6% | +0.130 | +0.101 to +0.159 | $+1338.92 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2034 vs market 0.2089 -> **model is sharper**

## 3:30 left (5820 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5761 | 65.8% | 64.6% | +0.013 | +0.001 to +0.024 | $+725.78 | PASSES |
| Lean (bet the side BTC is on now) | 5773 | 72.8% | 72.0% | +0.007 | -0.004 to +0.019 | $+431.81 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3298 | 37.1% | 32.5% | +0.045 | +0.031 to +0.060 | $+1490.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 624 | 63.3% | 51.0% | +0.123 | +0.086 to +0.160 | $+768.41 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1838 vs market 0.1877 -> **model is sharper**

## 3:00 left (5921 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5834 | 66.2% | 63.7% | +0.024 | +0.014 to +0.035 | $+1428.07 | PASSES |
| Lean (bet the side BTC is on now) | 5848 | 75.9% | 75.4% | +0.005 | -0.006 to +0.015 | $+272.67 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3715 | 31.7% | 27.9% | +0.038 | +0.026 to +0.051 | $+1418.45 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 216 | 84.3% | 72.2% | +0.120 | +0.071 to +0.169 | $+260.07 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1655 vs market 0.1681 -> **model is sharper**

## 2:00 left (6239 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5819 | 61.8% | 59.4% | +0.024 | +0.014 to +0.033 | $+1378.81 | PASSES |
| Lean (bet the side BTC is on now) | 5739 | 82.3% | 80.2% | +0.022 | +0.012 to +0.031 | $+1241.73 | PASSES |
| Edge (model beats the ask by 3c+) | 4680 | 21.6% | 19.5% | +0.020 | +0.011 to +0.030 | $+951.23 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 172 | 91.9% | 72.8% | +0.191 | +0.149 to +0.233 | $+328.52 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1280 vs market 0.1282 -> **model is sharper**

## 1:00 left (6175 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4605 | 49.3% | 46.3% | +0.029 | +0.020 to +0.038 | $+1351.21 | PASSES |
| Lean (bet the side BTC is on now) | 3835 | 86.6% | 81.7% | +0.050 | +0.039 to +0.060 | $+1907.11 | PASSES |
| Edge (model beats the ask by 3c+) | 5441 | 14.9% | 11.8% | +0.030 | +0.023 to +0.037 | $+1636.76 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0823 vs market 0.0890 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6476, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6474, bias $-1.74, sd $35.41 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7155 | 3673 | 55% | 57% |
| 60%-70% | 6633 | 4022 | 65% | 70% |
| 70%-80% | 5278 | 3587 | 75% | 83% |
| 80%-90% | 10578 | 4850 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6462 | 29475 | 0.1537 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6510 (6462 with decision logging, v16+)
- Markets with a signal: 1864
- Alerts attempted: 855 · delivered: 839 · delivery failed: 16
- Simulated fills (quote available, size not verified): 223
- Expired alerts: 616 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 770 markets, would have won 532, +758.01 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 333 markets, would have won 266, +897.89 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 33 markets, would have won 25, +44.55 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 788/839 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6800 · valid comparisons: 6170
- Missing/untrusted: 143 sampling gaps (>6s hole or <20 samples), 449 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.01, typical gap $17.14, worst $559.71
- Coinbase would have named the wrong winner: 138/6170 (2.2%)
- Rounds settling within $10 of the target: 712, wrong winner 127 (18%)
- Rounds settling within $25 of the target: 1733, wrong winner 134 (8%)
- Rounds settling within $50 of the target: 3057, wrong winner 134 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 838 (goal: 300)
- Simulated paper trades: 223 · no-trade (expired/unconfirmed): 615
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 96/223 = 43% vs break-even 44.7% (price paid + fee)
- Paper P&L after fees: -171.83 at $10 a trade · max drawdown: -263.51

## Ticket speed (measured, not assumed)

- Tickets: 855
- Coinbase trade -> we received it: median 994 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 385)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 419/838 | 419 | 0 | +570.38 |
| 10s | 377/838 | 461 | 0 | +484.01 |
| 20s | 317/838 | 521 | 0 | +173.78 |
| 30s | 223/838 | 615 | 0 | -171.83 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 619 · loops: 1021187 · loops over 5s: 60 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

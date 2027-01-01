# polybot report

Updated 2027-01-01 01:56 UTC | 47675 checkpoints logged | 41977 graded | 9680 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9632 settled rounds observed · 1255 alerts (1219 delivered) · **317 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 188/9200 valid rounds (2.0%) where Coinbase points at the wrong winner · missing 952
2. **Model vs market accuracy (Brier, lower is better):** model 0.1533 vs market 0.1570 on 9632 rounds -> model sharper
3. **Simulated profit after fees:** -378.28 on 317 trades of $10 · win rate 41% vs break-even 46%, 95% range per trade -2.50 to +0.11
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 317 trades at the live 0.11 coefficient -405.23 · zero fee -207.86. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 636/1219 · 10s 557/1219 · 20s 424/1219 · 30s 318/1219
5. **Max drawdown:** -447.03
6. **Loop health and missing data:** 924 runs, stalls over 5s 98/1524314 loops, longest BTC price gap 1162.7s · checks with no market quote 5584/47403 (book fallback used 15066) · bad close samples 200 · undelivered alerts 36 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 317/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 317/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 740/1217 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 317 tickets at every delay (right 131/317): 5s -467.97 · 10s -478.41 · 20s -465.77 · 30s -378.28. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 318, of which right 213/318. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7437 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7389 | 65.9% | 65.3% | +0.006 | -0.004 to +0.017 | $+450.88 | NO EDGE |
| Lean (bet the side BTC is on now) | 7400 | 67.9% | 67.5% | +0.003 | -0.007 to +0.014 | $+250.03 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3638 | 45.1% | 38.6% | +0.065 | +0.051 to +0.080 | $+2366.52 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1453 | 63.9% | 50.7% | +0.131 | +0.107 to +0.156 | $+1909.43 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2098 -> **model is sharper**

## 3:30 left (7952 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7888 | 65.7% | 64.2% | +0.016 | +0.006 to +0.025 | $+1241.70 | PASSES |
| Lean (bet the side BTC is on now) | 7903 | 72.5% | 71.6% | +0.008 | -0.001 to +0.018 | $+636.96 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4462 | 38.3% | 33.4% | +0.049 | +0.036 to +0.061 | $+2166.92 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 906 | 62.4% | 50.9% | +0.114 | +0.084 to +0.145 | $+1034.52 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1888 -> **model is sharper**

## 3:00 left (8200 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8100 | 65.9% | 63.5% | +0.024 | +0.016 to +0.033 | $+1982.04 | PASSES |
| Lean (bet the side BTC is on now) | 8114 | 75.7% | 74.9% | +0.008 | -0.001 to +0.017 | $+676.58 | NO EDGE |
| Edge (model beats the ask by 3c+) | 5051 | 32.4% | 28.5% | +0.039 | +0.028 to +0.050 | $+1960.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 292 | 85.6% | 72.2% | +0.134 | +0.094 to +0.175 | $+392.73 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1662 vs market 0.1686 -> **model is sharper**

## 2:00 left (9181 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8612 | 61.7% | 59.2% | +0.025 | +0.017 to +0.033 | $+2150.15 | PASSES |
| Lean (bet the side BTC is on now) | 8488 | 81.7% | 79.6% | +0.020 | +0.013 to +0.028 | $+1731.95 | PASSES |
| Edge (model beats the ask by 3c+) | 6853 | 22.6% | 20.1% | +0.024 | +0.016 to +0.032 | $+1663.66 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 274 | 90.5% | 72.2% | +0.183 | +0.148 to +0.218 | $+501.51 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1305 vs market 0.1310 -> **model is sharper**

## 1:00 left (9207 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6968 | 50.4% | 47.2% | +0.032 | +0.025 to +0.039 | $+2225.00 | PASSES |
| Lean (bet the side BTC is on now) | 5845 | 86.5% | 81.4% | +0.051 | +0.043 to +0.060 | $+2982.30 | PASSES |
| Edge (model beats the ask by 3c+) | 8111 | 14.7% | 12.0% | +0.028 | +0.022 to +0.033 | $+2235.11 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0842 vs market 0.0901 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9646, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9644, bias $-1.38, sd $31.12 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 10217 | 5275 | 55% | 57% |
| 60%-70% | 9244 | 5682 | 65% | 71% |
| 70%-80% | 7445 | 5141 | 75% | 83% |
| 80%-90% | 15060 | 7076 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9632 | 41797 | 0.1533 | 0.157 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9680 (9632 with decision logging, v16+)
- Markets with a signal: 2680
- Alerts attempted: 1255 · delivered: 1219 · delivery failed: 36
- Simulated fills (quote available, size not verified): 318
- Expired alerts: 901 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1080 markets, would have won 752, +1082.79 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 460 markets, would have won 370, +1253.69 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1161/1219 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 10152 · valid comparisons: 9200
- Missing/untrusted: 200 sampling gaps (>6s hole or <20 samples), 714 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.64, typical gap $14.18, worst $559.71
- Coinbase would have named the wrong winner: 188/9200 (2.0%)
- Rounds settling within $10 of the target: 1199, wrong winner 176 (15%)
- Rounds settling within $25 of the target: 2862, wrong winner 184 (6%)
- Rounds settling within $50 of the target: 4935, wrong winner 184 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1217 (goal: 300)
- Simulated paper trades: 317 · no-trade (expired/unconfirmed): 900
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 131/317 = 41% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -378.28 at $10 a trade · max drawdown: -447.03

## Ticket speed (measured, not assumed)

- Tickets: 1255
- Coinbase trade -> we received it: median 1006 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 614)
- Decision -> Discord accepted: median 1615 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 635/1217 | 582 | 0 | +651.07 |
| 10s | 556/1217 | 661 | 0 | +459.81 |
| 20s | 423/1217 | 794 | 0 | -28.61 |
| 30s | 317/1217 | 900 | 0 | -378.28 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 924 · loops: 1524314 · loops over 5s: 98 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

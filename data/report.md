# polybot report

Updated 2026-12-29 11:59 UTC | 44332 checkpoints logged | 39399 graded | 9003 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8955 settled rounds observed · 1170 alerts (1138 delivered) · **292 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 177/8550 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 887
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1573 on 8955 rounds -> model sharper
3. **Simulated profit after fees:** -331.95 on 292 trades of $10 · win rate 41% vs break-even 46%, 95% range per trade -2.50 to +0.23
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 292 trades at the live 0.11 coefficient -356.83 · zero fee -174.69. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 582/1138 · 10s 509/1138 · 20s 397/1138 · 30s 292/1138
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 859 runs, stalls over 5s 91/1417088 loops, longest BTC price gap 1162.7s · checks with no market quote 4820/44060 (book fallback used 14390) · bad close samples 190 · undelivered alerts 32 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 292/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 292/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 696/1137 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 292 tickets at every delay (right 121/292): 5s -429.30 · 10s -435.92 · 20s -419.61 · 30s -331.95. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 290, of which right 197/290. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7036 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6988 | 65.9% | 65.3% | +0.006 | -0.005 to +0.016 | $+394.57 | NO EDGE |
| Lean (bet the side BTC is on now) | 6999 | 67.9% | 67.6% | +0.003 | -0.007 to +0.014 | $+231.72 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3445 | 45.0% | 38.6% | +0.064 | +0.049 to +0.079 | $+2214.78 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1367 | 63.9% | 50.8% | +0.132 | +0.107 to +0.157 | $+1801.53 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2098 -> **model is sharper**

## 3:30 left (7512 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7449 | 65.9% | 64.2% | +0.016 | +0.007 to +0.026 | $+1220.34 | PASSES |
| Lean (bet the side BTC is on now) | 7464 | 72.4% | 71.7% | +0.007 | -0.002 to +0.017 | $+550.05 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4221 | 38.3% | 33.3% | +0.050 | +0.037 to +0.062 | $+2093.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 849 | 62.8% | 50.9% | +0.119 | +0.088 to +0.151 | $+1011.90 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1889 -> **model is sharper**

## 3:00 left (7735 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7638 | 66.1% | 63.5% | +0.026 | +0.017 to +0.035 | $+1997.32 | PASSES |
| Lean (bet the side BTC is on now) | 7654 | 75.7% | 74.9% | +0.008 | -0.001 to +0.017 | $+596.08 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4755 | 32.3% | 28.4% | +0.038 | +0.027 to +0.050 | $+1829.36 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 275 | 85.8% | 72.2% | +0.136 | +0.095 to +0.178 | $+375.26 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1684 -> **model is sharper**

## 2:00 left (8555 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8033 | 61.6% | 59.3% | +0.023 | +0.015 to +0.031 | $+1873.83 | PASSES |
| Lean (bet the side BTC is on now) | 7920 | 81.7% | 79.7% | +0.020 | +0.012 to +0.028 | $+1595.27 | PASSES |
| Edge (model beats the ask by 3c+) | 6365 | 22.5% | 20.1% | +0.024 | +0.016 to +0.032 | $+1530.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 253 | 90.1% | 72.1% | +0.180 | +0.143 to +0.217 | $+454.92 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1309 vs market 0.1313 -> **model is sharper**

## 1:00 left (8561 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6487 | 50.5% | 47.3% | +0.032 | +0.024 to +0.039 | $+2073.16 | PASSES |
| Lean (bet the side BTC is on now) | 5441 | 86.6% | 81.6% | +0.050 | +0.041 to +0.059 | $+2706.73 | PASSES |
| Edge (model beats the ask by 3c+) | 7541 | 14.6% | 11.9% | +0.027 | +0.021 to +0.033 | $+2049.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0840 vs market 0.0899 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8969, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=8967, bias $-1.36, sd $31.89 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9604 | 4944 | 55% | 57% |
| 60%-70% | 8722 | 5362 | 65% | 71% |
| 70%-80% | 6979 | 4810 | 75% | 83% |
| 80%-90% | 14083 | 6596 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8955 | 39219 | 0.1536 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9003 (8955 with decision logging, v16+)
- Markets with a signal: 2513
- Alerts attempted: 1170 · delivered: 1138 · delivery failed: 32
- Simulated fills (quote available, size not verified): 292
- Expired alerts: 846 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1007 markets, would have won 700, +1007.80 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 441 markets, would have won 354, +1193.43 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 58 markets, would have won 48, +109.14 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1083/1138 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9437 · valid comparisons: 8550
- Missing/untrusted: 190 sampling gaps (>6s hole or <20 samples), 659 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.63, typical gap $14.67, worst $559.71
- Coinbase would have named the wrong winner: 177/8550 (2.1%)
- Rounds settling within $10 of the target: 1101, wrong winner 166 (15%)
- Rounds settling within $25 of the target: 2647, wrong winner 173 (7%)
- Rounds settling within $50 of the target: 4561, wrong winner 173 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1137 (goal: 300)
- Simulated paper trades: 292 · no-trade (expired/unconfirmed): 845
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 121/292 = 41% vs break-even 45.5% (price paid + fee)
- Paper P&L after fees: -331.95 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1170
- Coinbase trade -> we received it: median 1002 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 582/1137 | 555 | 0 | +666.65 |
| 10s | 509/1137 | 628 | 0 | +473.29 |
| 20s | 397/1137 | 740 | 0 | +8.78 |
| 30s | 292/1137 | 845 | 0 | -331.95 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 859 · loops: 1417088 · loops over 5s: 91 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

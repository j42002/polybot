# polybot report

Updated 2026-12-27 14:35 UTC | 41934 checkpoints logged | 37805 graded | 8521 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8473 settled rounds observed · 1131 alerts (1103 delivered) · **284 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 167/8089 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 832
2. **Model vs market accuracy (Brier, lower is better):** model 0.1542 vs market 0.1577 on 8473 rounds -> model sharper
3. **Simulated profit after fees:** -311.49 on 284 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.48 to +0.29
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 284 trades at the live 0.11 coefficient -335.65 · zero fee -158.76. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 558/1103 · 10s 488/1103 · 20s 386/1103 · 30s 284/1103
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 812 runs, stalls over 5s 84/1339561 loops, longest BTC price gap 1162.7s · checks with no market quote 4016/41662 (book fallback used 14068) · bad close samples 181 · undelivered alerts 28 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 284/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 284/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 676/1102 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 284 tickets at every delay (right 118/284): 5s -409.99 · 10s -416.59 · 20s -399.26 · 30s -311.49. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 274, of which right 186/274. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6843 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6796 | 66.0% | 65.3% | +0.006 | -0.005 to +0.017 | $+410.88 | NO EDGE |
| Lean (bet the side BTC is on now) | 6806 | 67.8% | 67.5% | +0.002 | -0.009 to +0.013 | $+156.80 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3356 | 45.1% | 38.6% | +0.066 | +0.050 to +0.081 | $+2199.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1330 | 64.0% | 50.8% | +0.132 | +0.107 to +0.157 | $+1757.68 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2043 vs market 0.2104 -> **model is sharper**

## 3:30 left (7279 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7216 | 65.9% | 64.2% | +0.017 | +0.007 to +0.027 | $+1220.33 | PASSES |
| Lean (bet the side BTC is on now) | 7231 | 72.5% | 71.7% | +0.008 | -0.002 to +0.018 | $+563.90 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4099 | 38.2% | 33.3% | +0.049 | +0.036 to +0.062 | $+1995.40 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 822 | 62.5% | 50.8% | +0.117 | +0.085 to +0.150 | $+964.21 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1847 vs market 0.1890 -> **model is sharper**

## 3:00 left (7469 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7376 | 66.0% | 63.4% | +0.026 | +0.017 to +0.035 | $+1915.23 | PASSES |
| Lean (bet the side BTC is on now) | 7392 | 75.6% | 74.9% | +0.007 | -0.002 to +0.016 | $+522.02 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4593 | 32.2% | 28.5% | +0.037 | +0.026 to +0.049 | $+1721.50 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 267 | 85.4% | 72.1% | +0.133 | +0.091 to +0.176 | $+355.44 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1667 vs market 0.1690 -> **model is sharper**

## 2:00 left (8119 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7628 | 61.9% | 59.4% | +0.025 | +0.016 to +0.033 | $+1869.38 | PASSES |
| Lean (bet the side BTC is on now) | 7524 | 81.7% | 79.7% | +0.020 | +0.012 to +0.028 | $+1513.19 | PASSES |
| Edge (model beats the ask by 3c+) | 6036 | 22.3% | 20.1% | +0.022 | +0.014 to +0.031 | $+1333.00 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 236 | 89.8% | 72.3% | +0.175 | +0.136 to +0.214 | $+413.10 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1307 vs market 0.1310 -> **model is sharper**

## 1:00 left (8095 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6133 | 50.4% | 47.3% | +0.031 | +0.023 to +0.039 | $+1902.64 | PASSES |
| Lean (bet the side BTC is on now) | 5143 | 86.8% | 81.7% | +0.051 | +0.042 to +0.060 | $+2632.60 | PASSES |
| Edge (model beats the ask by 3c+) | 7125 | 14.6% | 11.9% | +0.027 | +0.021 to +0.033 | $+1927.92 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0835 vs market 0.0891 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8487, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=8485, bias $-1.38, sd $32.57 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9278 | 4754 | 55% | 57% |
| 60%-70% | 8412 | 5149 | 65% | 71% |
| 70%-80% | 6693 | 4598 | 75% | 83% |
| 80%-90% | 13411 | 6245 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8473 | 37625 | 0.1542 | 0.1577 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8521 (8473 with decision logging, v16+)
- Markets with a signal: 2431
- Alerts attempted: 1131 · delivered: 1103 · delivery failed: 28
- Simulated fills (quote available, size not verified): 284
- Expired alerts: 819 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 972 markets, would have won 670, +929.66 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 430 markets, would have won 344, +1157.82 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 55 markets, would have won 45, +98.21 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1048/1103 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8921 · valid comparisons: 8089
- Missing/untrusted: 181 sampling gaps (>6s hole or <20 samples), 613 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.68, typical gap $15.06, worst $559.71
- Coinbase would have named the wrong winner: 167/8089 (2.1%)
- Rounds settling within $10 of the target: 1015, wrong winner 156 (15%)
- Rounds settling within $25 of the target: 2467, wrong winner 163 (7%)
- Rounds settling within $50 of the target: 4263, wrong winner 163 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1102 (goal: 300)
- Simulated paper trades: 284 · no-trade (expired/unconfirmed): 818
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 118/284 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -311.49 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1131
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1614 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 558/1102 | 544 | 0 | +630.47 |
| 10s | 488/1102 | 614 | 0 | +441.02 |
| 20s | 386/1102 | 716 | 0 | -5.23 |
| 30s | 284/1102 | 818 | 0 | -311.49 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 812 · loops: 1339561 · loops over 5s: 84 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

# polybot report

Updated 2026-12-29 10:05 UTC | 44228 checkpoints logged | 39302 graded | 8981 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8933 settled rounds observed · 1168 alerts (1136 delivered) · **291 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 176/8529 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 886
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1572 on 8933 rounds -> model sharper
3. **Simulated profit after fees:** -321.41 on 291 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.47 to +0.26
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 291 trades at the live 0.11 coefficient -346.20 · zero fee -164.69. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 581/1136 · 10s 508/1136 · 20s 396/1136 · 30s 291/1136
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 857 runs, stalls over 5s 91/1413788 loops, longest BTC price gap 1162.7s · checks with no market quote 4816/43956 (book fallback used 14339) · bad close samples 190 · undelivered alerts 32 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 291/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 291/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 695/1135 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 291 tickets at every delay (right 121/291): 5s -418.76 · 10s -425.38 · 20s -409.07 · 30s -321.41. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 290, of which right 197/290. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7017 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6969 | 65.9% | 65.3% | +0.006 | -0.005 to +0.017 | $+409.90 | NO EDGE |
| Lean (bet the side BTC is on now) | 6980 | 67.9% | 67.6% | +0.003 | -0.008 to +0.014 | $+223.55 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3434 | 45.1% | 38.6% | +0.065 | +0.050 to +0.080 | $+2225.45 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1364 | 63.9% | 50.8% | +0.131 | +0.106 to +0.156 | $+1786.02 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2099 -> **model is sharper**

## 3:30 left (7493 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7430 | 65.9% | 64.3% | +0.016 | +0.006 to +0.026 | $+1208.00 | PASSES |
| Lean (bet the side BTC is on now) | 7445 | 72.5% | 71.7% | +0.007 | -0.002 to +0.017 | $+555.59 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4209 | 38.3% | 33.3% | +0.050 | +0.037 to +0.062 | $+2085.27 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 847 | 62.8% | 50.8% | +0.120 | +0.088 to +0.151 | $+1013.15 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1889 -> **model is sharper**

## 3:00 left (7717 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7620 | 66.1% | 63.5% | +0.026 | +0.017 to +0.035 | $+1985.18 | PASSES |
| Lean (bet the side BTC is on now) | 7636 | 75.7% | 74.9% | +0.008 | -0.001 to +0.017 | $+609.52 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4745 | 32.3% | 28.4% | +0.038 | +0.027 to +0.050 | $+1826.75 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 275 | 85.8% | 72.2% | +0.136 | +0.095 to +0.178 | $+375.26 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1684 -> **model is sharper**

## 2:00 left (8535 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8013 | 61.6% | 59.3% | +0.023 | +0.015 to +0.031 | $+1875.70 | PASSES |
| Lean (bet the side BTC is on now) | 7900 | 81.7% | 79.7% | +0.020 | +0.012 to +0.028 | $+1583.80 | PASSES |
| Edge (model beats the ask by 3c+) | 6351 | 22.5% | 20.1% | +0.024 | +0.016 to +0.032 | $+1521.53 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 252 | 90.1% | 72.1% | +0.179 | +0.142 to +0.217 | $+451.83 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1308 vs market 0.1312 -> **model is sharper**

## 1:00 left (8540 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6471 | 50.4% | 47.2% | +0.032 | +0.024 to +0.039 | $+2064.52 | PASSES |
| Lean (bet the side BTC is on now) | 5426 | 86.6% | 81.6% | +0.050 | +0.041 to +0.059 | $+2708.75 | PASSES |
| Edge (model beats the ask by 3c+) | 7521 | 14.6% | 11.9% | +0.027 | +0.021 to +0.033 | $+2037.42 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0840 vs market 0.0899 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8947, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=8945, bias $-1.36, sd $31.92 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9583 | 4932 | 55% | 57% |
| 60%-70% | 8694 | 5346 | 65% | 71% |
| 70%-80% | 6957 | 4796 | 75% | 83% |
| 80%-90% | 14057 | 6582 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8933 | 39122 | 0.1536 | 0.1572 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8981 (8933 with decision logging, v16+)
- Markets with a signal: 2507
- Alerts attempted: 1168 · delivered: 1136 · delivery failed: 32
- Simulated fills (quote available, size not verified): 291
- Expired alerts: 845 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1004 markets, would have won 697, +993.66 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 440 markets, would have won 353, +1188.97 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 58 markets, would have won 48, +109.14 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1081/1136 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9415 · valid comparisons: 8529
- Missing/untrusted: 190 sampling gaps (>6s hole or <20 samples), 658 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.63, typical gap $14.68, worst $559.71
- Coinbase would have named the wrong winner: 176/8529 (2.1%)
- Rounds settling within $10 of the target: 1097, wrong winner 165 (15%)
- Rounds settling within $25 of the target: 2640, wrong winner 172 (7%)
- Rounds settling within $50 of the target: 4548, wrong winner 172 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1135 (goal: 300)
- Simulated paper trades: 291 · no-trade (expired/unconfirmed): 844
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 121/291 = 42% vs break-even 45.5% (price paid + fee)
- Paper P&L after fees: -321.41 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1168
- Coinbase trade -> we received it: median 1002 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 581/1135 | 554 | 0 | +677.19 |
| 10s | 508/1135 | 627 | 0 | +483.83 |
| 20s | 396/1135 | 739 | 0 | +19.32 |
| 30s | 291/1135 | 844 | 0 | -321.41 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 857 · loops: 1413788 · loops over 5s: 91 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

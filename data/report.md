# polybot report

Updated 2027-01-01 05:45 UTC | 47888 checkpoints logged | 42111 graded | 9723 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9675 settled rounds observed · 1260 alerts (1223 delivered) · **322 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 195/9242 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 954
2. **Model vs market accuracy (Brier, lower is better):** model 0.1534 vs market 0.1570 on 9675 rounds -> model sharper
3. **Simulated profit after fees:** -343.91 on 322 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.36 to +0.22
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 322 trades at the live 0.11 coefficient -371.29 · zero fee -170.72. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 640/1223 · 10s 561/1223 · 20s 428/1223 · 30s 322/1223
5. **Max drawdown:** -447.03
6. **Loop health and missing data:** 928 runs, stalls over 5s 99/1530910 loops, longest BTC price gap 1162.7s · checks with no market quote 5667/47616 (book fallback used 15086) · bad close samples 201 · undelivered alerts 37 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 322/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 322/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 744/1222 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 322 tickets at every delay (right 135/322): 5s -434.37 · 10s -444.21 · 20s -431.10 · 30s -343.91. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 318, of which right 213/318. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7451 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7403 | 65.9% | 65.3% | +0.006 | -0.004 to +0.017 | $+452.30 | NO EDGE |
| Lean (bet the side BTC is on now) | 7414 | 67.9% | 67.5% | +0.004 | -0.007 to +0.014 | $+267.94 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3648 | 45.1% | 38.7% | +0.065 | +0.050 to +0.079 | $+2366.50 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1461 | 63.8% | 50.7% | +0.131 | +0.106 to +0.155 | $+1908.59 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2098 -> **model is sharper**

## 3:30 left (7972 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7907 | 65.7% | 64.1% | +0.016 | +0.006 to +0.025 | $+1238.90 | PASSES |
| Lean (bet the side BTC is on now) | 7923 | 72.5% | 71.6% | +0.008 | -0.001 to +0.018 | $+658.45 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4477 | 38.4% | 33.5% | +0.049 | +0.036 to +0.061 | $+2188.70 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 910 | 62.5% | 50.9% | +0.116 | +0.085 to +0.146 | $+1053.92 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1888 -> **model is sharper**

## 3:00 left (8222 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8122 | 65.9% | 63.5% | +0.024 | +0.015 to +0.033 | $+1979.48 | PASSES |
| Lean (bet the side BTC is on now) | 8136 | 75.7% | 74.9% | +0.008 | -0.001 to +0.017 | $+670.62 | NO EDGE |
| Edge (model beats the ask by 3c+) | 5067 | 32.4% | 28.5% | +0.039 | +0.028 to +0.050 | $+1964.84 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 292 | 85.6% | 72.2% | +0.134 | +0.094 to +0.175 | $+392.73 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1662 vs market 0.1687 -> **model is sharper**

## 2:00 left (9217 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8647 | 61.7% | 59.2% | +0.025 | +0.017 to +0.033 | $+2151.40 | PASSES |
| Lean (bet the side BTC is on now) | 8523 | 81.6% | 79.6% | +0.020 | +0.012 to +0.028 | $+1716.64 | PASSES |
| Edge (model beats the ask by 3c+) | 6882 | 22.6% | 20.2% | +0.024 | +0.016 to +0.032 | $+1637.01 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 275 | 90.2% | 72.2% | +0.180 | +0.144 to +0.215 | $+493.83 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1307 vs market 0.1310 -> **model is sharper**

## 1:00 left (9249 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7005 | 50.4% | 47.3% | +0.032 | +0.024 to +0.039 | $+2216.56 | PASSES |
| Lean (bet the side BTC is on now) | 5878 | 86.5% | 81.3% | +0.051 | +0.043 to +0.060 | $+3017.84 | PASSES |
| Edge (model beats the ask by 3c+) | 8148 | 14.8% | 12.0% | +0.028 | +0.022 to +0.033 | $+2255.64 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0846 vs market 0.0902 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9689, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9687, bias $-1.44, sd $31.07 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 10249 | 5291 | 55% | 57% |
| 60%-70% | 9273 | 5701 | 65% | 71% |
| 70%-80% | 7474 | 5161 | 75% | 83% |
| 80%-90% | 15104 | 7101 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9675 | 41931 | 0.1534 | 0.157 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9723 (9675 with decision logging, v16+)
- Markets with a signal: 2693
- Alerts attempted: 1260 · delivered: 1223 · delivery failed: 37
- Simulated fills (quote available, size not verified): 322
- Expired alerts: 901 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1083 markets, would have won 753, +1072.98 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 464 markets, would have won 372, +1254.95 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1165/1223 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 10196 · valid comparisons: 9242
- Missing/untrusted: 201 sampling gaps (>6s hole or <20 samples), 715 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.70, typical gap $14.19, worst $559.71
- Coinbase would have named the wrong winner: 195/9242 (2.1%)
- Rounds settling within $10 of the target: 1216, wrong winner 180 (15%)
- Rounds settling within $25 of the target: 2893, wrong winner 191 (7%)
- Rounds settling within $50 of the target: 4974, wrong winner 191 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1222 (goal: 300)
- Simulated paper trades: 322 · no-trade (expired/unconfirmed): 900
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 135/322 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -343.91 at $10 a trade · max drawdown: -447.03

## Ticket speed (measured, not assumed)

- Tickets: 1260
- Coinbase trade -> we received it: median 1008 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 614)
- Decision -> Discord accepted: median 1615 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 640/1222 | 582 | 0 | +684.67 |
| 10s | 561/1222 | 661 | 0 | +494.01 |
| 20s | 428/1222 | 794 | 0 | +6.06 |
| 30s | 322/1222 | 900 | 0 | -343.91 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 928 · loops: 1530910 · loops over 5s: 99 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

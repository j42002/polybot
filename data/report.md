# polybot report

Updated 2027-01-01 04:48 UTC | 47834 checkpoints logged | 42071 graded | 9713 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9665 settled rounds observed · 1258 alerts (1222 delivered) · **321 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 194/9231 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 954
2. **Model vs market accuracy (Brier, lower is better):** model 0.1534 vs market 0.1570 on 9665 rounds -> model sharper
3. **Simulated profit after fees:** -355.14 on 321 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.40 to +0.19
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 321 trades at the live 0.11 coefficient -382.44 · zero fee -182.46. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 639/1222 · 10s 560/1222 · 20s 427/1222 · 30s 321/1222
5. **Max drawdown:** -447.03
6. **Loop health and missing data:** 927 runs, stalls over 5s 98/1529264 loops, longest BTC price gap 1162.7s · checks with no market quote 5654/47562 (book fallback used 15085) · bad close samples 201 · undelivered alerts 36 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 321/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 321/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 743/1221 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 321 tickets at every delay (right 134/321): 5s -448.20 · 10s -458.04 · 20s -444.93 · 30s -355.14. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 318, of which right 213/318. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7447 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7399 | 65.9% | 65.3% | +0.006 | -0.004 to +0.016 | $+447.40 | NO EDGE |
| Lean (bet the side BTC is on now) | 7410 | 67.9% | 67.5% | +0.004 | -0.007 to +0.014 | $+260.44 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3645 | 45.1% | 38.6% | +0.065 | +0.050 to +0.079 | $+2362.67 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1458 | 63.8% | 50.7% | +0.131 | +0.106 to +0.155 | $+1904.77 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2098 -> **model is sharper**

## 3:30 left (7964 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7899 | 65.7% | 64.2% | +0.016 | +0.006 to +0.025 | $+1225.82 | PASSES |
| Lean (bet the side BTC is on now) | 7915 | 72.5% | 71.6% | +0.008 | -0.001 to +0.018 | $+650.16 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4469 | 38.3% | 33.4% | +0.049 | +0.036 to +0.061 | $+2173.73 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 908 | 62.4% | 50.9% | +0.115 | +0.084 to +0.146 | $+1045.35 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1888 -> **model is sharper**

## 3:00 left (8214 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8114 | 65.9% | 63.5% | +0.024 | +0.015 to +0.033 | $+1969.23 | PASSES |
| Lean (bet the side BTC is on now) | 8128 | 75.7% | 74.9% | +0.008 | -0.001 to +0.017 | $+655.18 | NO EDGE |
| Edge (model beats the ask by 3c+) | 5061 | 32.4% | 28.5% | +0.039 | +0.028 to +0.049 | $+1952.39 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 292 | 85.6% | 72.2% | +0.134 | +0.094 to +0.175 | $+392.73 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1663 vs market 0.1687 -> **model is sharper**

## 2:00 left (9207 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8638 | 61.7% | 59.2% | +0.025 | +0.017 to +0.032 | $+2142.26 | PASSES |
| Lean (bet the side BTC is on now) | 8514 | 81.6% | 79.6% | +0.020 | +0.012 to +0.028 | $+1704.29 | PASSES |
| Edge (model beats the ask by 3c+) | 6874 | 22.5% | 20.2% | +0.024 | +0.016 to +0.032 | $+1631.29 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 275 | 90.2% | 72.2% | +0.180 | +0.144 to +0.215 | $+493.83 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1307 vs market 0.1310 -> **model is sharper**

## 1:00 left (9239 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6997 | 50.4% | 47.2% | +0.032 | +0.025 to +0.039 | $+2227.24 | PASSES |
| Lean (bet the side BTC is on now) | 5870 | 86.5% | 81.3% | +0.051 | +0.043 to +0.060 | $+3000.81 | PASSES |
| Edge (model beats the ask by 3c+) | 8139 | 14.8% | 12.0% | +0.028 | +0.022 to +0.033 | $+2247.20 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0846 vs market 0.0902 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9679, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9677, bias $-1.43, sd $31.08 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 10235 | 5284 | 55% | 57% |
| 60%-70% | 9265 | 5696 | 65% | 70% |
| 70%-80% | 7467 | 5156 | 75% | 83% |
| 80%-90% | 15093 | 7095 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9665 | 41891 | 0.1534 | 0.157 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9713 (9665 with decision logging, v16+)
- Markets with a signal: 2688
- Alerts attempted: 1258 · delivered: 1222 · delivery failed: 36
- Simulated fills (quote available, size not verified): 321
- Expired alerts: 901 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1081 markets, would have won 752, +1075.12 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 463 markets, would have won 371, +1249.18 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1164/1222 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 10185 · valid comparisons: 9231
- Missing/untrusted: 201 sampling gaps (>6s hole or <20 samples), 715 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.69, typical gap $14.19, worst $559.71
- Coinbase would have named the wrong winner: 194/9231 (2.1%)
- Rounds settling within $10 of the target: 1210, wrong winner 179 (15%)
- Rounds settling within $25 of the target: 2884, wrong winner 190 (7%)
- Rounds settling within $50 of the target: 4964, wrong winner 190 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1221 (goal: 300)
- Simulated paper trades: 321 · no-trade (expired/unconfirmed): 900
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 134/321 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -355.14 at $10 a trade · max drawdown: -447.03

## Ticket speed (measured, not assumed)

- Tickets: 1258
- Coinbase trade -> we received it: median 1008 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 614)
- Decision -> Discord accepted: median 1615 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 639/1221 | 582 | 0 | +670.84 |
| 10s | 560/1221 | 661 | 0 | +480.18 |
| 20s | 427/1221 | 794 | 0 | -7.77 |
| 30s | 321/1221 | 900 | 0 | -355.14 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 927 · loops: 1529264 · loops over 5s: 98 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

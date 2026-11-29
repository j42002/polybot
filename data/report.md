# polybot report

Updated 2026-11-29 03:49 UTC | 5033 checkpoints logged | 4830 graded | 1019 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 971 settled rounds observed · 176 alerts (171 delivered) · **49 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 36/950 valid rounds (3.8%) where Coinbase points at the wrong winner · missing 50
2. **Model vs market accuracy (Brier, lower is better):** model 0.1597 vs market 0.1628 on 971 rounds -> model sharper
3. **Simulated profit after fees:** +6.10 on 49 trades of $10 · win rate 49% vs break-even 49%, 95% range per trade -3.14 to +3.39
4. **Quote available at simulated tap (size not verified):** 5s 66/171 · 10s 64/171 · 20s 57/171 · 30s 49/171
5. **Max drawdown:** -60.71
6. **Loop health and missing data:** 91 runs, stalls over 5s 15/150104 loops, longest BTC price gap 21.8s · checks with no market quote 110/4761 (book fallback used 1938) · bad close samples 21 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 49/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 49/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 105/171 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 49 tickets at every delay (right 24/49): 5s -2.05 · 10s -4.21 · 20s +8.26 · 30s +6.10. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 17, of which right 12/17. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (949 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 947 | 66.7% | 64.7% | +0.021 | -0.009 to +0.050 | $+195.10 | NO EDGE |
| Lean (bet the side BTC is on now) | 949 | 66.9% | 66.9% | -0.000 | -0.030 to +0.029 | $-0.31 | NO EDGE |
| Edge (model beats the ask by 3c+) | 496 | 51.2% | 42.9% | +0.083 | +0.043 to +0.123 | $+413.12 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 240 | 65.4% | 52.0% | +0.134 | +0.073 to +0.195 | $+320.97 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2078 vs market 0.2160 -> **model is sharper**

## 3:30 left (967 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 963 | 66.5% | 63.4% | +0.030 | +0.003 to +0.058 | $+292.57 | PASSES |
| Lean (bet the side BTC is on now) | 967 | 70.1% | 71.0% | -0.008 | -0.036 to +0.019 | $-81.12 | NO EDGE |
| Edge (model beats the ask by 3c+) | 555 | 38.2% | 35.8% | +0.024 | -0.012 to +0.061 | $+133.88 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 118 | 55.1% | 51.9% | +0.032 | -0.056 to +0.120 | $+37.62 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1936 vs market 0.1939 -> **model is sharper**

## 3:00 left (973 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 970 | 65.3% | 62.5% | +0.027 | +0.001 to +0.053 | $+263.80 | PASSES |
| Lean (bet the side BTC is on now) | 971 | 75.2% | 74.1% | +0.011 | -0.016 to +0.037 | $+102.37 | NO EDGE |
| Edge (model beats the ask by 3c+) | 601 | 34.9% | 31.4% | +0.035 | +0.003 to +0.067 | $+211.09 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 55 | 85.5% | 71.9% | +0.136 | +0.040 to +0.232 | $+74.79 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1702 vs market 0.1739 -> **model is sharper**

## 2:00 left (978 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 926 | 61.7% | 58.9% | +0.027 | +0.005 to +0.050 | $+254.05 | PASSES |
| Lean (bet the side BTC is on now) | 911 | 82.3% | 79.9% | +0.024 | +0.001 to +0.047 | $+218.95 | PASSES |
| Edge (model beats the ask by 3c+) | 722 | 23.0% | 21.1% | +0.019 | -0.005 to +0.043 | $+134.58 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 29 | 93.1% | 73.8% | +0.193 | +0.099 to +0.286 | $+55.84 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1276 vs market 0.1264 -> **market is sharper**

## 1:00 left (963 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 724 | 48.9% | 47.7% | +0.012 | -0.011 to +0.035 | $+88.66 | NO EDGE |
| Lean (bet the side BTC is on now) | 612 | 85.3% | 81.5% | +0.038 | +0.011 to +0.065 | $+232.65 | PASSES |
| Edge (model beats the ask by 3c+) | 852 | 15.0% | 12.0% | +0.031 | +0.013 to +0.049 | $+261.27 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0879 vs market 0.0940 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1019, bias $-0.04, sd $0.51 (set BASIS_SD near 1)
- spot at open: n=1019, bias $-4.39, sd $20.91 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1183 | 603 | 55% | 56% |
| 60%-70% | 1080 | 645 | 65% | 69% |
| 70%-80% | 914 | 595 | 75% | 80% |
| 80%-90% | 1642 | 725 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 971 | 4650 | 0.1597 | 0.1628 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1019 (971 with decision logging, v16+)
- Markets with a signal: 391
- Alerts attempted: 176 · delivered: 171 · delivery failed: 5
- Simulated fills (quote available, size not verified): 49
- Expired alerts: 122 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 155 markets, would have won 103, +86.96 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 80 markets, would have won 60, +178.78 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 10 markets, would have won 7, +9.56 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 156/171 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1000 · valid comparisons: 950
- Missing/untrusted: 21 sampling gaps (>6s hole or <20 samples), 29 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-3.37, typical gap $4.20, worst $20.80
- Coinbase would have named the wrong winner: 36/950 (3.8%)
- Rounds settling within $10 of the target: 154, wrong winner 35 (23%)
- Rounds settling within $25 of the target: 372, wrong winner 36 (10%)
- Rounds settling within $50 of the target: 597, wrong winner 36 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 171 (goal: 300)
- Simulated paper trades: 49 · no-trade (expired/unconfirmed): 122
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 24/49 = 49% vs break-even 49.1% (price paid + fee)
- Paper P&L after fees: +6.10 at $10 a trade · max drawdown: -60.71

## Ticket speed (measured, not assumed)

- Tickets: 176
- Coinbase trade -> we received it: median 1027 ms (worst 6396)
- Coinbase request round trip: median 14 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 70 ms (worst 240)
- Decision -> Discord accepted: median 1541 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 66/171 | 105 | 0 | +82.40 |
| 10s | 64/171 | 107 | 0 | +53.04 |
| 20s | 57/171 | 114 | 0 | +52.83 |
| 30s | 49/171 | 122 | 0 | +6.10 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 91 · loops: 150104 · loops over 5s: 15 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

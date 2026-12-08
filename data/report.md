# polybot report

Updated 2026-12-08 03:34 UTC | 16937 checkpoints logged | 16320 graded | 3451 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3403 settled rounds observed · 516 alerts (509 delivered) · **132 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 90/3251 valid rounds (2.8%) where Coinbase points at the wrong winner · missing 274
2. **Model vs market accuracy (Brier, lower is better):** model 0.1543 vs market 0.1580 on 3403 rounds -> model sharper
3. **Simulated profit after fees:** -176.12 on 132 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.30 to +0.63
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 132 trades at the live 0.11 coefficient -187.40 · zero fee -104.78. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 233/509 · 10s 218/509 · 20s 183/509 · 30s 132/509
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 321 runs, stalls over 5s 24/529576 loops, longest BTC price gap 21.8s · checks with no market quote 505/16665 (book fallback used 6387) · bad close samples 69 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 132/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 132/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 307/508 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 132 tickets at every delay (right 55/132): 5s -195.35 · 10s -200.48 · 20s -185.18 · 30s -176.12. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 101, of which right 71/101. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3119 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3082 | 66.5% | 65.4% | +0.012 | -0.005 to +0.028 | $+354.97 | NO EDGE |
| Lean (bet the side BTC is on now) | 3085 | 67.7% | 67.6% | +0.001 | -0.015 to +0.017 | $+32.50 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1588 | 45.4% | 38.5% | +0.069 | +0.047 to +0.091 | $+1098.00 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 648 | 63.0% | 50.6% | +0.124 | +0.087 to +0.161 | $+804.31 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2109 -> **model is sharper**

## 3:30 left (3297 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3249 | 66.5% | 64.5% | +0.020 | +0.005 to +0.034 | $+637.97 | PASSES |
| Lean (bet the side BTC is on now) | 3255 | 73.0% | 71.8% | +0.012 | -0.003 to +0.027 | $+391.07 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1905 | 37.7% | 33.0% | +0.046 | +0.028 to +0.065 | $+885.19 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 364 | 62.9% | 51.5% | +0.114 | +0.066 to +0.163 | $+416.59 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1825 vs market 0.1864 -> **model is sharper**

## 3:00 left (3320 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3256 | 67.4% | 64.2% | +0.032 | +0.018 to +0.045 | $+1026.34 | PASSES |
| Lean (bet the side BTC is on now) | 3260 | 76.0% | 75.5% | +0.005 | -0.009 to +0.019 | $+154.10 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2116 | 31.5% | 28.1% | +0.034 | +0.018 to +0.051 | $+728.19 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 133 | 87.2% | 72.2% | +0.151 | +0.093 to +0.208 | $+200.20 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1637 vs market 0.1659 -> **model is sharper**

## 2:00 left (3316 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3057 | 60.7% | 59.2% | +0.015 | +0.002 to +0.028 | $+461.55 | PASSES |
| Lean (bet the side BTC is on now) | 2995 | 82.1% | 80.3% | +0.017 | +0.004 to +0.030 | $+519.18 | PASSES |
| Edge (model beats the ask by 3c+) | 2508 | 20.6% | 19.2% | +0.014 | +0.001 to +0.027 | $+346.93 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 84 | 89.3% | 72.6% | +0.167 | +0.099 to +0.234 | $+139.87 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1277 vs market 0.1271 -> **market is sharper**

## 1:00 left (3268 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2392 | 49.2% | 45.8% | +0.034 | +0.021 to +0.046 | $+802.16 | PASSES |
| Lean (bet the side BTC is on now) | 1952 | 86.4% | 81.3% | +0.051 | +0.036 to +0.065 | $+985.94 | PASSES |
| Edge (model beats the ask by 3c+) | 2881 | 14.8% | 11.7% | +0.031 | +0.021 to +0.040 | $+883.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0817 vs market 0.0891 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3420, bias $-0.01, sd $0.28 (set BASIS_SD near 0)
- spot at open: n=3419, bias $-4.50, sd $37.84 (set BASIS_SD near 38)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3994 | 2022 | 55% | 57% |
| 60%-70% | 3567 | 2158 | 65% | 71% |
| 70%-80% | 2933 | 1957 | 75% | 82% |
| 80%-90% | 5815 | 2579 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3403 | 16140 | 0.1543 | 0.158 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3451 (3403 with decision logging, v16+)
- Markets with a signal: 1115
- Alerts attempted: 516 · delivered: 509 · delivery failed: 7
- Simulated fills (quote available, size not verified): 132
- Expired alerts: 377 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 442 markets, would have won 300, +391.04 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 215 markets, would have won 171, +583.19 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 20 markets, would have won 14, +17.95 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 468/509 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3525 · valid comparisons: 3251
- Missing/untrusted: 69 sampling gaps (>6s hole or <20 samples), 173 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.99, typical gap $8.40, worst $359.05
- Coinbase would have named the wrong winner: 90/3251 (2.8%)
- Rounds settling within $10 of the target: 339, wrong winner 84 (25%)
- Rounds settling within $25 of the target: 847, wrong winner 90 (11%)
- Rounds settling within $50 of the target: 1488, wrong winner 90 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 508 (goal: 300)
- Simulated paper trades: 132 · no-trade (expired/unconfirmed): 376
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 55/132 = 42% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -176.12 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 516
- Coinbase trade -> we received it: median 994 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1584 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 233/508 | 275 | 0 | +242.83 |
| 10s | 218/508 | 290 | 0 | +191.92 |
| 20s | 183/508 | 325 | 0 | +14.91 |
| 30s | 132/508 | 376 | 0 | -176.12 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 321 · loops: 529576 · loops over 5s: 24 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

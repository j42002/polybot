# polybot report

Updated 2026-12-30 09:54 UTC | 45534 checkpoints logged | 40269 graded | 9246 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9198 settled rounds observed · 1195 alerts (1162 delivered) · **304 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 180/8785 valid rounds (2.0%) where Coinbase points at the wrong winner · missing 905
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1572 on 9198 rounds -> model sharper
3. **Simulated profit after fees:** -330.73 on 304 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.42 to +0.25
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 304 trades at the live 0.11 coefficient -356.56 · zero fee -167.32. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 599/1162 · 10s 525/1162 · 20s 410/1162 · 30s 304/1162
5. **Max drawdown:** -393.37
6. **Loop health and missing data:** 882 runs, stalls over 5s 94/1455029 loops, longest BTC price gap 1162.7s · checks with no market quote 5154/45262 (book fallback used 14590) · bad close samples 193 · undelivered alerts 33 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 304/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 304/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 710/1161 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 304 tickets at every delay (right 127/304): 5s -420.13 · 10s -426.75 · 20s -414.39 · 30s -330.73. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 295, of which right 201/295. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7159 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7111 | 65.9% | 65.3% | +0.006 | -0.005 to +0.017 | $+424.02 | NO EDGE |
| Lean (bet the side BTC is on now) | 7122 | 67.9% | 67.6% | +0.003 | -0.007 to +0.014 | $+225.01 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3499 | 45.1% | 38.6% | +0.065 | +0.050 to +0.080 | $+2267.51 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1387 | 64.1% | 50.7% | +0.134 | +0.109 to +0.158 | $+1854.49 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2100 -> **model is sharper**

## 3:30 left (7655 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7592 | 65.9% | 64.2% | +0.017 | +0.007 to +0.026 | $+1254.58 | PASSES |
| Lean (bet the side BTC is on now) | 7607 | 72.5% | 71.7% | +0.008 | -0.002 to +0.018 | $+605.49 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4299 | 38.4% | 33.4% | +0.049 | +0.037 to +0.062 | $+2115.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 873 | 62.4% | 50.9% | +0.116 | +0.084 to +0.147 | $+1008.86 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1887 -> **model is sharper**

## 3:00 left (7886 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7789 | 66.0% | 63.5% | +0.026 | +0.017 to +0.035 | $+2007.62 | PASSES |
| Lean (bet the side BTC is on now) | 7803 | 75.8% | 74.9% | +0.009 | -0.000 to +0.018 | $+670.75 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4844 | 32.3% | 28.4% | +0.039 | +0.027 to +0.050 | $+1866.58 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 279 | 86.0% | 72.2% | +0.138 | +0.097 to +0.179 | $+385.32 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1683 -> **model is sharper**

## 2:00 left (8776 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8244 | 61.6% | 59.3% | +0.023 | +0.015 to +0.031 | $+1914.94 | PASSES |
| Lean (bet the side BTC is on now) | 8125 | 81.7% | 79.7% | +0.020 | +0.012 to +0.028 | $+1662.08 | PASSES |
| Edge (model beats the ask by 3c+) | 6546 | 22.5% | 20.1% | +0.024 | +0.016 to +0.032 | $+1593.01 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 259 | 90.3% | 72.1% | +0.183 | +0.146 to +0.219 | $+473.00 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1306 vs market 0.1312 -> **model is sharper**

## 1:00 left (8793 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6655 | 50.4% | 47.2% | +0.032 | +0.025 to +0.040 | $+2143.61 | PASSES |
| Lean (bet the side BTC is on now) | 5582 | 86.5% | 81.5% | +0.050 | +0.042 to +0.059 | $+2813.45 | PASSES |
| Edge (model beats the ask by 3c+) | 7748 | 14.8% | 12.0% | +0.028 | +0.022 to +0.034 | $+2182.83 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0843 vs market 0.0906 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9212, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9210, bias $-1.35, sd $31.57 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9814 | 5058 | 55% | 57% |
| 60%-70% | 8898 | 5476 | 65% | 71% |
| 70%-80% | 7127 | 4916 | 75% | 83% |
| 80%-90% | 14419 | 6757 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9198 | 40089 | 0.1535 | 0.1572 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9246 (9198 with decision logging, v16+)
- Markets with a signal: 2564
- Alerts attempted: 1195 · delivered: 1162 · delivery failed: 33
- Simulated fills (quote available, size not verified): 304
- Expired alerts: 858 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1027 markets, would have won 714, +1030.88 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 447 markets, would have won 359, +1210.10 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1107/1162 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9690 · valid comparisons: 8785
- Missing/untrusted: 193 sampling gaps (>6s hole or <20 samples), 674 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.63, typical gap $14.48, worst $559.71
- Coinbase would have named the wrong winner: 180/8785 (2.0%)
- Rounds settling within $10 of the target: 1147, wrong winner 169 (15%)
- Rounds settling within $25 of the target: 2730, wrong winner 176 (6%)
- Rounds settling within $50 of the target: 4691, wrong winner 176 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1161 (goal: 300)
- Simulated paper trades: 304 · no-trade (expired/unconfirmed): 857
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 127/304 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -330.73 at $10 a trade · max drawdown: -393.37

## Ticket speed (measured, not assumed)

- Tickets: 1195
- Coinbase trade -> we received it: median 1005 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 236s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 599/1161 | 562 | 0 | +706.38 |
| 10s | 525/1161 | 636 | 0 | +506.73 |
| 20s | 410/1161 | 751 | 0 | +22.77 |
| 30s | 304/1161 | 857 | 0 | -330.73 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 882 · loops: 1455029 · loops over 5s: 94 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

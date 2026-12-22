---
polybot_auto: true
updated: 2026-12-22 20:55 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-22 20:21 UTC | 35782 checkpoints logged | 32738 graded | 7272 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7224 settled rounds observed · 969 alerts (950 delivered) · **248 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 148/6897 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 706
2. **Model vs market accuracy (Brier, lower is better):** model 0.1537 vs market 0.1576 on 7224 rounds -> model sharper
3. **Simulated profit after fees:** -316.07 on 248 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.75 to +0.20
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 248 trades at the live 0.11 coefficient -337.33 · zero fee -181.52. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 471/950 · 10s 411/950 · 20s 344/950 · 30s 248/950
5. **Max drawdown:** -364.20
6. **Loop health and missing data:** 692 runs, stalls over 5s 66/1141613 loops, longest BTC price gap 1162.7s · checks with no market quote 2930/35510 (book fallback used 12162) · bad close samples 158 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 248/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 248/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 582/948 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 248 tickets at every delay (right 102/248): 5s -410.85 · 10s -417.89 · 20s -404.02 · 30s -316.07. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 223, of which right 152/223. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6003 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5957 | 65.9% | 65.4% | +0.005 | -0.006 to +0.017 | $+305.35 | NO EDGE |
| Lean (bet the side BTC is on now) | 5966 | 67.9% | 67.6% | +0.003 | -0.008 to +0.015 | $+194.39 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2949 | 45.1% | 38.5% | +0.067 | +0.051 to +0.083 | $+1970.24 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1163 | 63.8% | 50.7% | +0.131 | +0.104 to +0.158 | $+1523.20 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2096 -> **model is sharper**

## 3:30 left (6360 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6300 | 65.8% | 64.4% | +0.015 | +0.004 to +0.025 | $+920.79 | PASSES |
| Lean (bet the side BTC is on now) | 6313 | 72.6% | 71.8% | +0.008 | -0.003 to +0.018 | $+475.27 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3601 | 37.7% | 33.0% | +0.048 | +0.034 to +0.062 | $+1722.07 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 696 | 62.8% | 51.0% | +0.118 | +0.083 to +0.153 | $+821.73 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1885 -> **model is sharper**

## 3:00 left (6489 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6400 | 66.1% | 63.6% | +0.026 | +0.016 to +0.036 | $+1633.93 | PASSES |
| Lean (bet the side BTC is on now) | 6416 | 75.8% | 75.1% | +0.006 | -0.004 to +0.016 | $+396.19 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4047 | 32.2% | 28.3% | +0.039 | +0.027 to +0.051 | $+1578.10 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 236 | 84.7% | 72.2% | +0.125 | +0.079 to +0.172 | $+295.78 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1683 -> **model is sharper**

## 2:00 left (6982 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6538 | 62.1% | 59.5% | +0.026 | +0.017 to +0.034 | $+1683.53 | PASSES |
| Lean (bet the side BTC is on now) | 6450 | 82.2% | 79.9% | +0.023 | +0.014 to +0.032 | $+1497.63 | PASSES |
| Edge (model beats the ask by 3c+) | 5217 | 22.1% | 20.0% | +0.021 | +0.012 to +0.030 | $+1096.85 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 204 | 91.2% | 72.5% | +0.187 | +0.147 to +0.227 | $+381.88 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1290 vs market 0.1298 -> **model is sharper**

## 1:00 left (6904 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5196 | 49.8% | 46.7% | +0.031 | +0.023 to +0.039 | $+1613.91 | PASSES |
| Lean (bet the side BTC is on now) | 4343 | 86.6% | 81.6% | +0.050 | +0.041 to +0.060 | $+2189.59 | PASSES |
| Edge (model beats the ask by 3c+) | 6066 | 15.0% | 11.9% | +0.030 | +0.024 to +0.037 | $+1838.95 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0828 vs market 0.0896 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7238, bias $-0.00, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7236, bias $-1.43, sd $34.48 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7976 | 4086 | 55% | 57% |
| 60%-70% | 7280 | 4451 | 65% | 71% |
| 70%-80% | 5829 | 3982 | 75% | 83% |
| 80%-90% | 11642 | 5378 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7224 | 32558 | 0.1537 | 0.1576 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7272 (7224 with decision logging, v16+)
- Markets with a signal: 2102
- Alerts attempted: 969 · delivered: 950 · delivery failed: 19
- Simulated fills (quote available, size not verified): 248
- Expired alerts: 702 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 853 markets, would have won 588, +809.25 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 379 markets, would have won 304, +1028.02 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 5 markets, would have won 1, -14.63 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 44 markets, would have won 34, +61.37 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 898/950 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7603 · valid comparisons: 6897
- Missing/untrusted: 158 sampling gaps (>6s hole or <20 samples), 510 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.77, typical gap $16.26, worst $559.71
- Coinbase would have named the wrong winner: 148/6897 (2.1%)
- Rounds settling within $10 of the target: 824, wrong winner 137 (17%)
- Rounds settling within $25 of the target: 2018, wrong winner 144 (7%)
- Rounds settling within $50 of the target: 3531, wrong winner 144 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 948 (goal: 300)
- Simulated paper trades: 248 · no-trade (expired/unconfirmed): 700
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 102/248 = 41% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -316.07 at $10 a trade · max drawdown: -364.20

## Ticket speed (measured, not assumed)

- Tickets: 969
- Coinbase trade -> we received it: median 999 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1622 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 471/948 | 477 | 0 | +447.43 |
| 10s | 411/948 | 537 | 0 | +316.22 |
| 20s | 344/948 | 604 | 0 | +24.36 |
| 30s | 248/948 | 700 | 0 | -316.07 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 692 · loops: 1141613 · loops over 5s: 66 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

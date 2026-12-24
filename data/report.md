# polybot report

Updated 2026-12-24 00:54 UTC | 37345 checkpoints logged | 34054 graded | 7588 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7540 settled rounds observed · 1011 alerts (989 delivered) · **256 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 153/7200 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 733
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1573 on 7540 rounds -> model sharper
3. **Simulated profit after fees:** -321.38 on 256 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.71 to +0.20
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 256 trades at the live 0.11 coefficient -343.32 · zero fee -182.64. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 489/989 · 10s 426/989 · 20s 353/989 · 30s 256/989
5. **Max drawdown:** -374.55
6. **Loop health and missing data:** 722 runs, stalls over 5s 71/1191096 loops, longest BTC price gap 1162.7s · checks with no market quote 3178/37073 (book fallback used 12679) · bad close samples 165 · undelivered alerts 22 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 256/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 256/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 603/988 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 256 tickets at every delay (right 105/256): 5s -421.46 · 10s -427.86 · 20s -409.33 · 30s -321.38. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 233, of which right 158/233. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6219 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6173 | 66.0% | 65.4% | +0.006 | -0.005 to +0.018 | $+391.03 | NO EDGE |
| Lean (bet the side BTC is on now) | 6182 | 67.9% | 67.6% | +0.003 | -0.008 to +0.014 | $+187.54 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3053 | 45.0% | 38.5% | +0.065 | +0.050 to +0.081 | $+1995.95 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1210 | 63.5% | 50.7% | +0.128 | +0.101 to +0.154 | $+1546.35 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2096 -> **model is sharper**

## 3:30 left (6597 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6536 | 65.9% | 64.3% | +0.016 | +0.005 to +0.026 | $+1025.75 | PASSES |
| Lean (bet the side BTC is on now) | 6549 | 72.6% | 71.8% | +0.008 | -0.003 to +0.018 | $+499.45 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3731 | 38.0% | 33.1% | +0.049 | +0.035 to +0.062 | $+1824.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 722 | 63.0% | 51.0% | +0.121 | +0.086 to +0.155 | $+870.72 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1884 -> **model is sharper**

## 3:00 left (6751 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6660 | 66.2% | 63.5% | +0.027 | +0.017 to +0.037 | $+1782.17 | PASSES |
| Lean (bet the side BTC is on now) | 6676 | 75.7% | 75.1% | +0.007 | -0.003 to +0.017 | $+452.05 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4191 | 32.1% | 28.3% | +0.038 | +0.026 to +0.050 | $+1597.01 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 246 | 85.4% | 72.3% | +0.131 | +0.087 to +0.176 | $+322.59 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1681 -> **model is sharper**

## 2:00 left (7281 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6824 | 62.0% | 59.4% | +0.026 | +0.017 to +0.034 | $+1758.11 | PASSES |
| Lean (bet the side BTC is on now) | 6732 | 82.2% | 79.9% | +0.023 | +0.015 to +0.032 | $+1580.12 | PASSES |
| Edge (model beats the ask by 3c+) | 5429 | 22.0% | 20.0% | +0.021 | +0.012 to +0.029 | $+1120.85 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 210 | 91.4% | 72.5% | +0.189 | +0.151 to +0.228 | $+397.93 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1295 -> **model is sharper**

## 1:00 left (7206 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5423 | 49.9% | 46.8% | +0.031 | +0.023 to +0.039 | $+1676.15 | PASSES |
| Lean (bet the side BTC is on now) | 4537 | 86.7% | 81.6% | +0.051 | +0.041 to +0.061 | $+2307.87 | PASSES |
| Edge (model beats the ask by 3c+) | 6334 | 14.9% | 12.0% | +0.029 | +0.023 to +0.035 | $+1841.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0830 vs market 0.0893 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7554, bias $-0.00, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7552, bias $-1.49, sd $34.01 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8302 | 4253 | 55% | 57% |
| 60%-70% | 7566 | 4632 | 65% | 71% |
| 70%-80% | 6049 | 4137 | 75% | 83% |
| 80%-90% | 12126 | 5603 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7540 | 33874 | 0.1536 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7588 (7540 with decision logging, v16+)
- Markets with a signal: 2185
- Alerts attempted: 1011 · delivered: 989 · delivery failed: 22
- Simulated fills (quote available, size not verified): 256
- Expired alerts: 733 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 885 markets, would have won 611, +844.34 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 389 markets, would have won 313, +1066.36 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 6 markets, would have won 2, -11.45 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 46 markets, would have won 36, +68.23 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 936/989 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7933 · valid comparisons: 7200
- Missing/untrusted: 165 sampling gaps (>6s hole or <20 samples), 530 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.80, typical gap $15.92, worst $559.71
- Coinbase would have named the wrong winner: 153/7200 (2.1%)
- Rounds settling within $10 of the target: 863, wrong winner 142 (16%)
- Rounds settling within $25 of the target: 2117, wrong winner 149 (7%)
- Rounds settling within $50 of the target: 3697, wrong winner 149 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 988 (goal: 300)
- Simulated paper trades: 256 · no-trade (expired/unconfirmed): 732
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 105/256 = 41% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -321.38 at $10 a trade · max drawdown: -374.55

## Ticket speed (measured, not assumed)

- Tickets: 1011
- Coinbase trade -> we received it: median 1002 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 489/988 | 499 | 0 | +468.77 |
| 10s | 426/988 | 562 | 0 | +322.26 |
| 20s | 353/988 | 635 | 0 | +8.48 |
| 30s | 256/988 | 732 | 0 | -321.38 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 722 · loops: 1191096 · loops over 5s: 71 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

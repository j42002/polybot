---
polybot_auto: true
updated: 2026-12-31 00:00 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-30 23:16 UTC | 46265 checkpoints logged | 40876 graded | 9394 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9346 settled rounds observed · 1217 alerts (1183 delivered) · **306 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 182/8926 valid rounds (2.0%) where Coinbase points at the wrong winner · missing 918
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1573 on 9346 rounds -> model sharper
3. **Simulated profit after fees:** -331.07 on 306 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.41 to +0.25
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 306 trades at the live 0.11 coefficient -357.09 · zero fee -166.49. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 612/1183 · 10s 535/1183 · 20s 412/1183 · 30s 306/1183
5. **Max drawdown:** -393.37
6. **Loop health and missing data:** 896 runs, stalls over 5s 95/1478124 loops, longest BTC price gap 1162.7s · checks with no market quote 5275/45993 (book fallback used 14792) · bad close samples 196 · undelivered alerts 34 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 306/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 306/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 723/1182 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 306 tickets at every delay (right 128/306): 5s -418.52 · 10s -427.00 · 20s -414.73 · 30s -331.07. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 306, of which right 207/306. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7262 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7214 | 66.0% | 65.3% | +0.007 | -0.004 to +0.017 | $+490.39 | NO EDGE |
| Lean (bet the side BTC is on now) | 7225 | 67.9% | 67.6% | +0.004 | -0.007 to +0.014 | $+263.92 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3550 | 45.0% | 38.6% | +0.064 | +0.050 to +0.079 | $+2288.81 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1406 | 64.0% | 50.7% | +0.133 | +0.108 to +0.158 | $+1870.69 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2098 -> **model is sharper**

## 3:30 left (7763 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7699 | 65.8% | 64.2% | +0.016 | +0.006 to +0.025 | $+1203.93 | PASSES |
| Lean (bet the side BTC is on now) | 7714 | 72.5% | 71.7% | +0.008 | -0.002 to +0.018 | $+604.63 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4357 | 38.3% | 33.5% | +0.049 | +0.036 to +0.061 | $+2119.42 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 891 | 62.5% | 51.0% | +0.115 | +0.084 to +0.146 | $+1026.93 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1887 -> **model is sharper**

## 3:00 left (8000 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7902 | 66.0% | 63.5% | +0.025 | +0.016 to +0.034 | $+1977.22 | PASSES |
| Lean (bet the side BTC is on now) | 7916 | 75.7% | 74.9% | +0.008 | -0.001 to +0.017 | $+638.97 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4916 | 32.4% | 28.5% | +0.039 | +0.028 to +0.050 | $+1913.69 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 282 | 85.8% | 72.2% | +0.136 | +0.095 to +0.177 | $+383.15 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1686 -> **model is sharper**

## 2:00 left (8916 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8374 | 61.6% | 59.3% | +0.023 | +0.016 to +0.031 | $+1956.75 | PASSES |
| Lean (bet the side BTC is on now) | 8252 | 81.7% | 79.6% | +0.020 | +0.013 to +0.028 | $+1684.61 | PASSES |
| Edge (model beats the ask by 3c+) | 6649 | 22.6% | 20.1% | +0.024 | +0.016 to +0.033 | $+1626.94 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 263 | 90.5% | 72.1% | +0.184 | +0.148 to +0.220 | $+484.78 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1307 vs market 0.1314 -> **model is sharper**

## 1:00 left (8935 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6764 | 50.4% | 47.2% | +0.032 | +0.025 to +0.039 | $+2166.82 | PASSES |
| Lean (bet the side BTC is on now) | 5672 | 86.5% | 81.4% | +0.051 | +0.042 to +0.060 | $+2882.83 | PASSES |
| Edge (model beats the ask by 3c+) | 7872 | 14.8% | 11.9% | +0.028 | +0.023 to +0.034 | $+2240.09 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0843 vs market 0.0908 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9360, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9358, bias $-1.32, sd $31.41 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9975 | 5143 | 55% | 57% |
| 60%-70% | 9038 | 5556 | 65% | 71% |
| 70%-80% | 7243 | 5000 | 75% | 83% |
| 80%-90% | 14609 | 6857 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9346 | 40696 | 0.1535 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9394 (9346 with decision logging, v16+)
- Markets with a signal: 2603
- Alerts attempted: 1217 · delivered: 1183 · delivery failed: 34
- Simulated fills (quote available, size not verified): 306
- Expired alerts: 877 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1047 markets, would have won 727, +1043.44 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 448 markets, would have won 360, +1215.06 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1125/1183 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9844 · valid comparisons: 8926
- Missing/untrusted: 196 sampling gaps (>6s hole or <20 samples), 684 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.62, typical gap $14.37, worst $559.71
- Coinbase would have named the wrong winner: 182/8926 (2.0%)
- Rounds settling within $10 of the target: 1166, wrong winner 171 (15%)
- Rounds settling within $25 of the target: 2780, wrong winner 178 (6%)
- Rounds settling within $50 of the target: 4781, wrong winner 178 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1182 (goal: 300)
- Simulated paper trades: 306 · no-trade (expired/unconfirmed): 876
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 128/306 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -331.07 at $10 a trade · max drawdown: -393.37

## Ticket speed (measured, not assumed)

- Tickets: 1217
- Coinbase trade -> we received it: median 1005 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 614)
- Decision -> Discord accepted: median 1618 ms (worst 10698)
- Time left on the timer when sent: median 236s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 612/1182 | 570 | 0 | +698.43 |
| 10s | 535/1182 | 647 | 0 | +513.22 |
| 20s | 412/1182 | 770 | 0 | +22.43 |
| 30s | 306/1182 | 876 | 0 | -331.07 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 896 · loops: 1478124 · loops over 5s: 95 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

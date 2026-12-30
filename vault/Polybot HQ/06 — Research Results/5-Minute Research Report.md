---
polybot_auto: true
updated: 2026-12-30 20:25 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-30 20:24 UTC | 46109 checkpoints logged | 40737 graded | 9363 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9315 settled rounds observed · 1215 alerts (1181 delivered) · **306 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 182/8896 valid rounds (2.0%) where Coinbase points at the wrong winner · missing 915
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1574 on 9315 rounds -> model sharper
3. **Simulated profit after fees:** -331.07 on 306 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.41 to +0.25
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 306 trades at the live 0.11 coefficient -357.09 · zero fee -166.49. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 611/1181 · 10s 535/1181 · 20s 412/1181 · 30s 306/1181
5. **Max drawdown:** -393.37
6. **Loop health and missing data:** 893 runs, stalls over 5s 95/1473174 loops, longest BTC price gap 1162.7s · checks with no market quote 5260/45837 (book fallback used 14740) · bad close samples 195 · undelivered alerts 34 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 306/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 306/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 722/1180 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 306 tickets at every delay (right 128/306): 5s -418.52 · 10s -427.00 · 20s -414.73 · 30s -331.07. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 305, of which right 207/305. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7236 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7188 | 65.9% | 65.3% | +0.006 | -0.004 to +0.017 | $+461.30 | NO EDGE |
| Lean (bet the side BTC is on now) | 7199 | 67.9% | 67.6% | +0.004 | -0.007 to +0.014 | $+267.74 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3539 | 45.1% | 38.6% | +0.065 | +0.051 to +0.080 | $+2310.08 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1404 | 64.0% | 50.7% | +0.133 | +0.109 to +0.158 | $+1870.16 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2100 -> **model is sharper**

## 3:30 left (7737 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7674 | 65.8% | 64.2% | +0.016 | +0.006 to +0.026 | $+1220.98 | PASSES |
| Lean (bet the side BTC is on now) | 7689 | 72.4% | 71.7% | +0.008 | -0.002 to +0.017 | $+584.85 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4341 | 38.4% | 33.5% | +0.049 | +0.036 to +0.061 | $+2118.75 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 887 | 62.5% | 51.0% | +0.115 | +0.084 to +0.146 | $+1019.51 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1845 vs market 0.1888 -> **model is sharper**

## 3:00 left (7973 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7876 | 66.0% | 63.5% | +0.025 | +0.016 to +0.034 | $+1975.34 | PASSES |
| Lean (bet the side BTC is on now) | 7890 | 75.7% | 74.9% | +0.008 | -0.001 to +0.017 | $+625.67 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4898 | 32.4% | 28.5% | +0.039 | +0.028 to +0.050 | $+1910.30 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 282 | 85.8% | 72.2% | +0.136 | +0.095 to +0.177 | $+383.15 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1687 -> **model is sharper**

## 2:00 left (8886 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8348 | 61.6% | 59.3% | +0.023 | +0.015 to +0.031 | $+1929.15 | PASSES |
| Lean (bet the side BTC is on now) | 8227 | 81.6% | 79.6% | +0.020 | +0.012 to +0.028 | $+1635.27 | PASSES |
| Edge (model beats the ask by 3c+) | 6627 | 22.6% | 20.1% | +0.024 | +0.016 to +0.033 | $+1619.77 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 262 | 90.5% | 72.1% | +0.184 | +0.148 to +0.220 | $+481.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1308 vs market 0.1314 -> **model is sharper**

## 1:00 left (8905 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6744 | 50.4% | 47.2% | +0.032 | +0.025 to +0.040 | $+2169.73 | PASSES |
| Lean (bet the side BTC is on now) | 5657 | 86.5% | 81.4% | +0.051 | +0.042 to +0.059 | $+2865.07 | PASSES |
| Edge (model beats the ask by 3c+) | 7845 | 14.8% | 12.0% | +0.029 | +0.023 to +0.034 | $+2243.06 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0843 vs market 0.0909 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9329, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9327, bias $-1.35, sd $31.44 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9934 | 5125 | 55% | 57% |
| 60%-70% | 9009 | 5541 | 65% | 71% |
| 70%-80% | 7220 | 4981 | 75% | 83% |
| 80%-90% | 14563 | 6835 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9315 | 40557 | 0.1535 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9363 (9315 with decision logging, v16+)
- Markets with a signal: 2597
- Alerts attempted: 1215 · delivered: 1181 · delivery failed: 34
- Simulated fills (quote available, size not verified): 306
- Expired alerts: 875 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1044 markets, would have won 725, +1038.83 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 447 markets, would have won 359, +1210.10 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1123/1181 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9811 · valid comparisons: 8896
- Missing/untrusted: 195 sampling gaps (>6s hole or <20 samples), 682 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.62, typical gap $14.39, worst $559.71
- Coinbase would have named the wrong winner: 182/8896 (2.0%)
- Rounds settling within $10 of the target: 1164, wrong winner 171 (15%)
- Rounds settling within $25 of the target: 2771, wrong winner 178 (6%)
- Rounds settling within $50 of the target: 4766, wrong winner 178 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1180 (goal: 300)
- Simulated paper trades: 306 · no-trade (expired/unconfirmed): 874
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 128/306 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -331.07 at $10 a trade · max drawdown: -393.37

## Ticket speed (measured, not assumed)

- Tickets: 1215
- Coinbase trade -> we received it: median 1006 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 614)
- Decision -> Discord accepted: median 1618 ms (worst 10698)
- Time left on the timer when sent: median 236s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 611/1180 | 569 | 0 | +708.98 |
| 10s | 535/1180 | 645 | 0 | +513.22 |
| 20s | 412/1180 | 768 | 0 | +22.43 |
| 30s | 306/1180 | 874 | 0 | -331.07 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 893 · loops: 1473174 · loops over 5s: 95 (0.01%)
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

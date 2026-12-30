---
polybot_auto: true
updated: 2026-12-30 17:17 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-30 16:35 UTC | 45902 checkpoints logged | 40576 graded | 9321 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9273 settled rounds observed · 1209 alerts (1175 delivered) · **305 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 180/8856 valid rounds (2.0%) where Coinbase points at the wrong winner · missing 911
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1574 on 9273 rounds -> model sharper
3. **Simulated profit after fees:** -341.41 on 305 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.45 to +0.21
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 305 trades at the live 0.11 coefficient -367.35 · zero fee -177.32. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 606/1175 · 10s 531/1175 · 20s 411/1175 · 30s 305/1175
5. **Max drawdown:** -393.37
6. **Loop health and missing data:** 889 runs, stalls over 5s 95/1466575 loops, longest BTC price gap 1162.7s · checks with no market quote 5213/45630 (book fallback used 14699) · bad close samples 195 · undelivered alerts 34 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 305/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 305/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 719/1174 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 305 tickets at every delay (right 127/305): 5s -430.72 · 10s -437.34 · 20s -425.07 · 30s -341.41. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 301, of which right 205/301. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7212 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7164 | 65.9% | 65.3% | +0.006 | -0.005 to +0.017 | $+433.60 | NO EDGE |
| Lean (bet the side BTC is on now) | 7175 | 67.9% | 67.6% | +0.003 | -0.007 to +0.014 | $+234.22 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3528 | 45.2% | 38.6% | +0.066 | +0.051 to +0.081 | $+2322.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1398 | 64.1% | 50.7% | +0.134 | +0.109 to +0.158 | $+1868.41 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2102 -> **model is sharper**

## 3:30 left (7710 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7647 | 65.9% | 64.3% | +0.016 | +0.007 to +0.026 | $+1244.19 | PASSES |
| Lean (bet the side BTC is on now) | 7662 | 72.4% | 71.7% | +0.007 | -0.002 to +0.017 | $+565.93 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4328 | 38.4% | 33.5% | +0.049 | +0.037 to +0.062 | $+2132.00 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 881 | 62.4% | 50.9% | +0.115 | +0.084 to +0.146 | $+1013.34 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1888 -> **model is sharper**

## 3:00 left (7945 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7848 | 66.0% | 63.5% | +0.026 | +0.017 to +0.035 | $+2004.07 | PASSES |
| Lean (bet the side BTC is on now) | 7862 | 75.7% | 74.9% | +0.008 | -0.001 to +0.017 | $+641.68 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4884 | 32.4% | 28.5% | +0.039 | +0.028 to +0.050 | $+1914.19 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 281 | 85.8% | 72.2% | +0.136 | +0.095 to +0.176 | $+380.83 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1686 -> **model is sharper**

## 2:00 left (8844 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8308 | 61.6% | 59.2% | +0.023 | +0.015 to +0.031 | $+1934.01 | PASSES |
| Lean (bet the side BTC is on now) | 8187 | 81.7% | 79.6% | +0.020 | +0.012 to +0.028 | $+1668.07 | PASSES |
| Edge (model beats the ask by 3c+) | 6595 | 22.6% | 20.1% | +0.024 | +0.016 to +0.032 | $+1608.09 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 261 | 90.4% | 72.1% | +0.183 | +0.147 to +0.219 | $+478.41 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1307 vs market 0.1313 -> **model is sharper**

## 1:00 left (8865 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6713 | 50.4% | 47.2% | +0.032 | +0.025 to +0.039 | $+2144.82 | PASSES |
| Lean (bet the side BTC is on now) | 5631 | 86.5% | 81.5% | +0.050 | +0.042 to +0.059 | $+2841.17 | PASSES |
| Edge (model beats the ask by 3c+) | 7811 | 14.8% | 12.0% | +0.028 | +0.023 to +0.034 | $+2205.56 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0843 vs market 0.0907 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9287, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9285, bias $-1.33, sd $31.50 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9888 | 5102 | 55% | 57% |
| 60%-70% | 8971 | 5517 | 65% | 71% |
| 70%-80% | 7189 | 4957 | 75% | 83% |
| 80%-90% | 14517 | 6809 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9273 | 40396 | 0.1535 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9321 (9273 with decision logging, v16+)
- Markets with a signal: 2584
- Alerts attempted: 1209 · delivered: 1175 · delivery failed: 34
- Simulated fills (quote available, size not verified): 305
- Expired alerts: 870 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1036 markets, would have won 719, +1024.35 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 447 markets, would have won 359, +1210.10 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1117/1175 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9767 · valid comparisons: 8856
- Missing/untrusted: 195 sampling gaps (>6s hole or <20 samples), 678 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.62, typical gap $14.42, worst $559.71
- Coinbase would have named the wrong winner: 180/8856 (2.0%)
- Rounds settling within $10 of the target: 1156, wrong winner 169 (15%)
- Rounds settling within $25 of the target: 2756, wrong winner 176 (6%)
- Rounds settling within $50 of the target: 4739, wrong winner 176 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1174 (goal: 300)
- Simulated paper trades: 305 · no-trade (expired/unconfirmed): 869
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 127/305 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -341.41 at $10 a trade · max drawdown: -393.37

## Ticket speed (measured, not assumed)

- Tickets: 1209
- Coinbase trade -> we received it: median 1006 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 236s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 606/1174 | 568 | 0 | +708.85 |
| 10s | 531/1174 | 643 | 0 | +504.37 |
| 20s | 411/1174 | 763 | 0 | +12.09 |
| 30s | 305/1174 | 869 | 0 | -341.41 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 889 · loops: 1466575 · loops over 5s: 95 (0.01%)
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

---
polybot_auto: true
updated: 2026-12-31 01:11 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-31 01:10 UTC | 46371 checkpoints logged | 40961 graded | 9415 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9367 settled rounds observed · 1218 alerts (1184 delivered) · **307 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 182/8947 valid rounds (2.0%) where Coinbase points at the wrong winner · missing 919
2. **Model vs market accuracy (Brier, lower is better):** model 0.1534 vs market 0.1572 on 9367 rounds -> model sharper
3. **Simulated profit after fees:** -341.70 on 307 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.44 to +0.21
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 307 trades at the live 0.11 coefficient -367.82 · zero fee -176.49. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 613/1184 · 10s 536/1184 · 20s 413/1184 · 30s 307/1184
5. **Max drawdown:** -393.37
6. **Loop health and missing data:** 898 runs, stalls over 5s 95/1481424 loops, longest BTC price gap 1162.7s · checks with no market quote 5297/46099 (book fallback used 14803) · bad close samples 196 · undelivered alerts 34 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 307/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 307/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 723/1183 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 307 tickets at every delay (right 128/307): 5s -429.12 · 10s -437.60 · 20s -425.36 · 30s -341.70. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 306, of which right 207/306. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7276 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7228 | 66.0% | 65.3% | +0.007 | -0.004 to +0.017 | $+496.23 | NO EDGE |
| Lean (bet the side BTC is on now) | 7239 | 68.0% | 67.6% | +0.004 | -0.007 to +0.014 | $+269.77 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3556 | 45.0% | 38.5% | +0.065 | +0.050 to +0.079 | $+2295.12 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1407 | 64.0% | 50.7% | +0.133 | +0.109 to +0.158 | $+1875.36 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2097 -> **model is sharper**

## 3:30 left (7777 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7713 | 65.7% | 64.2% | +0.015 | +0.006 to +0.025 | $+1189.19 | PASSES |
| Lean (bet the side BTC is on now) | 7728 | 72.5% | 71.7% | +0.008 | -0.002 to +0.018 | $+613.42 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4367 | 38.3% | 33.4% | +0.048 | +0.036 to +0.061 | $+2115.01 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 892 | 62.4% | 51.0% | +0.115 | +0.084 to +0.146 | $+1023.00 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1886 -> **model is sharper**

## 3:00 left (8015 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7916 | 66.0% | 63.5% | +0.025 | +0.016 to +0.034 | $+1968.82 | PASSES |
| Lean (bet the side BTC is on now) | 7930 | 75.7% | 74.9% | +0.008 | -0.001 to +0.017 | $+664.18 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4927 | 32.4% | 28.5% | +0.039 | +0.028 to +0.050 | $+1918.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 283 | 85.9% | 72.2% | +0.137 | +0.096 to +0.177 | $+386.92 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1685 -> **model is sharper**

## 2:00 left (8937 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8388 | 61.6% | 59.3% | +0.023 | +0.016 to +0.031 | $+1970.87 | PASSES |
| Lean (bet the side BTC is on now) | 8266 | 81.7% | 79.6% | +0.021 | +0.013 to +0.029 | $+1707.67 | PASSES |
| Edge (model beats the ask by 3c+) | 6666 | 22.6% | 20.1% | +0.025 | +0.017 to +0.033 | $+1641.60 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 265 | 90.6% | 72.1% | +0.185 | +0.149 to +0.220 | $+489.05 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1306 vs market 0.1314 -> **model is sharper**

## 1:00 left (8956 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6775 | 50.3% | 47.2% | +0.032 | +0.025 to +0.039 | $+2158.82 | PASSES |
| Lean (bet the side BTC is on now) | 5680 | 86.5% | 81.4% | +0.051 | +0.042 to +0.060 | $+2897.68 | PASSES |
| Edge (model beats the ask by 3c+) | 7890 | 14.8% | 11.9% | +0.028 | +0.023 to +0.034 | $+2243.05 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0842 vs market 0.0907 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9381, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9379, bias $-1.31, sd $31.40 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9986 | 5151 | 55% | 57% |
| 60%-70% | 9051 | 5564 | 65% | 71% |
| 70%-80% | 7257 | 5012 | 75% | 83% |
| 80%-90% | 14656 | 6876 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9367 | 40781 | 0.1534 | 0.1572 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9415 (9367 with decision logging, v16+)
- Markets with a signal: 2608
- Alerts attempted: 1218 · delivered: 1184 · delivery failed: 34
- Simulated fills (quote available, size not verified): 307
- Expired alerts: 877 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1049 markets, would have won 729, +1047.71 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 450 markets, would have won 362, +1223.49 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1126/1184 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9866 · valid comparisons: 8947
- Missing/untrusted: 196 sampling gaps (>6s hole or <20 samples), 685 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.61, typical gap $14.35, worst $559.71
- Coinbase would have named the wrong winner: 182/8947 (2.0%)
- Rounds settling within $10 of the target: 1167, wrong winner 171 (15%)
- Rounds settling within $25 of the target: 2782, wrong winner 178 (6%)
- Rounds settling within $50 of the target: 4785, wrong winner 178 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1183 (goal: 300)
- Simulated paper trades: 307 · no-trade (expired/unconfirmed): 876
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 128/307 = 42% vs break-even 45.5% (price paid + fee)
- Paper P&L after fees: -341.70 at $10 a trade · max drawdown: -393.37

## Ticket speed (measured, not assumed)

- Tickets: 1218
- Coinbase trade -> we received it: median 1005 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 614)
- Decision -> Discord accepted: median 1618 ms (worst 10698)
- Time left on the timer when sent: median 236s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 613/1183 | 570 | 0 | +687.83 |
| 10s | 536/1183 | 647 | 0 | +502.62 |
| 20s | 413/1183 | 770 | 0 | +11.80 |
| 30s | 307/1183 | 876 | 0 | -341.70 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 898 · loops: 1481424 · loops over 5s: 95 (0.01%)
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

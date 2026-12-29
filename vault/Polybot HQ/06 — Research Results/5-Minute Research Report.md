---
polybot_auto: true
updated: 2026-12-29 23:55 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-29 23:26 UTC | 44959 checkpoints logged | 39845 graded | 9130 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9082 settled rounds observed · 1181 alerts (1149 delivered) · **297 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 178/8672 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 897
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1574 on 9082 rounds -> model sharper
3. **Simulated profit after fees:** -337.49 on 297 trades of $10 · win rate 41% vs break-even 46%, 95% range per trade -2.49 to +0.22
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 297 trades at the live 0.11 coefficient -362.72 · zero fee -177.94. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 589/1149 · 10s 516/1149 · 20s 403/1149 · 30s 297/1149
5. **Max drawdown:** -393.37
6. **Loop health and missing data:** 871 runs, stalls over 5s 92/1436887 loops, longest BTC price gap 1162.7s · checks with no market quote 5004/44687 (book fallback used 14481) · bad close samples 192 · undelivered alerts 32 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 297/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 297/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 702/1148 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 297 tickets at every delay (right 123/297): 5s -432.43 · 10s -439.05 · 20s -425.15 · 30s -337.49. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 292, of which right 199/292. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7094 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7046 | 65.9% | 65.3% | +0.006 | -0.005 to +0.016 | $+397.03 | NO EDGE |
| Lean (bet the side BTC is on now) | 7057 | 67.8% | 67.5% | +0.003 | -0.008 to +0.014 | $+201.51 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3472 | 45.1% | 38.6% | +0.065 | +0.050 to +0.080 | $+2251.11 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1378 | 64.1% | 50.7% | +0.133 | +0.109 to +0.158 | $+1837.95 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2101 -> **model is sharper**

## 3:30 left (7584 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7521 | 65.9% | 64.3% | +0.016 | +0.006 to +0.026 | $+1208.54 | PASSES |
| Lean (bet the side BTC is on now) | 7536 | 72.4% | 71.7% | +0.007 | -0.003 to +0.017 | $+548.19 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4262 | 38.3% | 33.4% | +0.050 | +0.037 to +0.062 | $+2111.35 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 862 | 62.6% | 50.9% | +0.118 | +0.086 to +0.149 | $+1014.09 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1846 vs market 0.1891 -> **model is sharper**

## 3:00 left (7812 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7715 | 66.0% | 63.5% | +0.025 | +0.016 to +0.035 | $+1960.07 | PASSES |
| Lean (bet the side BTC is on now) | 7731 | 75.7% | 74.9% | +0.008 | -0.002 to +0.017 | $+589.61 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4797 | 32.3% | 28.4% | +0.039 | +0.028 to +0.050 | $+1869.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 277 | 85.9% | 72.2% | +0.137 | +0.096 to +0.178 | $+380.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1662 vs market 0.1686 -> **model is sharper**

## 2:00 left (8673 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8146 | 61.6% | 59.2% | +0.024 | +0.016 to +0.032 | $+1926.84 | PASSES |
| Lean (bet the side BTC is on now) | 8032 | 81.7% | 79.7% | +0.021 | +0.013 to +0.029 | $+1661.68 | PASSES |
| Edge (model beats the ask by 3c+) | 6462 | 22.6% | 20.1% | +0.025 | +0.016 to +0.033 | $+1584.32 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 257 | 90.3% | 72.1% | +0.182 | +0.145 to +0.219 | $+467.97 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1308 vs market 0.1314 -> **model is sharper**

## 1:00 left (8682 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6581 | 50.3% | 47.2% | +0.032 | +0.024 to +0.039 | $+2097.81 | PASSES |
| Lean (bet the side BTC is on now) | 5519 | 86.6% | 81.5% | +0.050 | +0.042 to +0.059 | $+2780.43 | PASSES |
| Edge (model beats the ask by 3c+) | 7647 | 14.8% | 12.0% | +0.028 | +0.022 to +0.034 | $+2135.02 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0841 vs market 0.0904 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9096, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9094, bias $-1.39, sd $31.72 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9714 | 5004 | 55% | 57% |
| 60%-70% | 8818 | 5426 | 65% | 71% |
| 70%-80% | 7056 | 4866 | 75% | 83% |
| 80%-90% | 14246 | 6677 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9082 | 39665 | 0.1536 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9130 (9082 with decision logging, v16+)
- Markets with a signal: 2541
- Alerts attempted: 1181 · delivered: 1149 · delivery failed: 32
- Simulated fills (quote available, size not verified): 297
- Expired alerts: 852 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1019 markets, would have won 709, +1029.89 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 446 markets, would have won 359, +1213.81 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1094/1149 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9569 · valid comparisons: 8672
- Missing/untrusted: 192 sampling gaps (>6s hole or <20 samples), 667 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.65, typical gap $14.57, worst $559.71
- Coinbase would have named the wrong winner: 178/8672 (2.1%)
- Rounds settling within $10 of the target: 1126, wrong winner 167 (15%)
- Rounds settling within $25 of the target: 2692, wrong winner 174 (6%)
- Rounds settling within $50 of the target: 4631, wrong winner 174 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1148 (goal: 300)
- Simulated paper trades: 297 · no-trade (expired/unconfirmed): 851
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 123/297 = 41% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -337.49 at $10 a trade · max drawdown: -393.37

## Ticket speed (measured, not assumed)

- Tickets: 1181
- Coinbase trade -> we received it: median 1002 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1615 ms (worst 10698)
- Time left on the timer when sent: median 236s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 589/1148 | 559 | 0 | +685.55 |
| 10s | 516/1148 | 632 | 0 | +492.19 |
| 20s | 403/1148 | 745 | 0 | +12.01 |
| 30s | 297/1148 | 851 | 0 | -337.49 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 871 · loops: 1436887 · loops over 5s: 92 (0.01%)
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

---
polybot_auto: true
updated: 2026-12-21 08:07 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-21 07:15 UTC | 33797 checkpoints logged | 31106 graded | 6870 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6822 settled rounds observed · 913 alerts (894 delivered) · **234 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 144/6514 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 660
2. **Model vs market accuracy (Brier, lower is better):** model 0.1539 vs market 0.1574 on 6822 rounds -> model sharper
3. **Simulated profit after fees:** -226.74 on 234 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.50 to +0.56
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 234 trades at the live 0.11 coefficient -246.83 · zero fee -99.56. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 440/894 · 10s 392/894 · 20s 329/894 · 30s 234/894
5. **Max drawdown:** -274.87
6. **Loop health and missing data:** 653 runs, stalls over 5s 65/1077267 loops, longest BTC price gap 1162.7s · checks with no market quote 2577/33525 (book fallback used 11583) · bad close samples 151 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 234/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 234/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 551/893 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 234 tickets at every delay (right 99/234): 5s -320.58 · 10s -326.26 · 20s -312.38 · 30s -226.74. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 206, of which right 141/206. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5737 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5691 | 65.9% | 65.5% | +0.004 | -0.008 to +0.016 | $+233.51 | NO EDGE |
| Lean (bet the side BTC is on now) | 5700 | 67.9% | 67.7% | +0.003 | -0.009 to +0.015 | $+155.70 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2829 | 44.5% | 38.2% | +0.063 | +0.047 to +0.079 | $+1780.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1102 | 63.5% | 50.6% | +0.129 | +0.101 to +0.157 | $+1420.01 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2094 -> **model is sharper**

## 3:30 left (6074 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6014 | 65.9% | 64.5% | +0.014 | +0.003 to +0.025 | $+863.96 | PASSES |
| Lean (bet the side BTC is on now) | 6027 | 72.7% | 71.9% | +0.008 | -0.003 to +0.019 | $+460.06 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3443 | 37.6% | 32.8% | +0.047 | +0.033 to +0.061 | $+1631.06 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 660 | 63.8% | 51.2% | +0.126 | +0.091 to +0.162 | $+833.89 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1883 -> **model is sharper**

## 3:00 left (6187 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6100 | 66.0% | 63.6% | +0.024 | +0.014 to +0.034 | $+1475.01 | PASSES |
| Lean (bet the side BTC is on now) | 6114 | 75.8% | 75.2% | +0.006 | -0.005 to +0.016 | $+345.41 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3876 | 31.7% | 28.1% | +0.037 | +0.024 to +0.049 | $+1427.50 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 221 | 84.2% | 72.2% | +0.119 | +0.071 to +0.168 | $+263.41 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1683 -> **model is sharper**

## 2:00 left (6590 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6161 | 62.1% | 59.5% | +0.026 | +0.017 to +0.035 | $+1592.42 | PASSES |
| Lean (bet the side BTC is on now) | 6076 | 82.3% | 80.0% | +0.023 | +0.014 to +0.032 | $+1393.70 | PASSES |
| Edge (model beats the ask by 3c+) | 4927 | 21.8% | 19.8% | +0.020 | +0.011 to +0.029 | $+988.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 191 | 91.1% | 72.6% | +0.185 | +0.144 to +0.226 | $+353.04 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1283 vs market 0.1285 -> **model is sharper**

## 1:00 left (6518 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4884 | 49.6% | 46.6% | +0.030 | +0.021 to +0.039 | $+1460.89 | PASSES |
| Lean (bet the side BTC is on now) | 4075 | 86.6% | 81.6% | +0.049 | +0.039 to +0.060 | $+2016.53 | PASSES |
| Edge (model beats the ask by 3c+) | 5735 | 14.8% | 11.9% | +0.029 | +0.023 to +0.036 | $+1690.63 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0827 vs market 0.0888 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6836, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6834, bias $-1.44, sd $35.26 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7570 | 3877 | 55% | 57% |
| 60%-70% | 6921 | 4215 | 65% | 70% |
| 70%-80% | 5533 | 3771 | 75% | 83% |
| 80%-90% | 11071 | 5091 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6822 | 30926 | 0.1539 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6870 (6822 with decision logging, v16+)
- Markets with a signal: 1985
- Alerts attempted: 913 · delivered: 894 · delivery failed: 19
- Simulated fills (quote available, size not verified): 234
- Expired alerts: 660 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 807 markets, would have won 555, +763.50 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 363 markets, would have won 291, +981.06 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 38 markets, would have won 28, +40.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 843/894 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7174 · valid comparisons: 6514
- Missing/untrusted: 151 sampling gaps (>6s hole or <20 samples), 471 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.82, typical gap $16.72, worst $559.71
- Coinbase would have named the wrong winner: 144/6514 (2.2%)
- Rounds settling within $10 of the target: 768, wrong winner 133 (17%)
- Rounds settling within $25 of the target: 1880, wrong winner 140 (7%)
- Rounds settling within $50 of the target: 3290, wrong winner 140 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 893 (goal: 300)
- Simulated paper trades: 234 · no-trade (expired/unconfirmed): 659
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 99/234 = 42% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -226.74 at $10 a trade · max drawdown: -274.87

## Ticket speed (measured, not assumed)

- Tickets: 913
- Coinbase trade -> we received it: median 996 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 385)
- Decision -> Discord accepted: median 1619 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 440/893 | 453 | 0 | +508.83 |
| 10s | 392/893 | 501 | 0 | +404.11 |
| 20s | 329/893 | 564 | 0 | +108.25 |
| 30s | 234/893 | 659 | 0 | -226.74 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 653 · loops: 1077267 · loops over 5s: 65 (0.01%)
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

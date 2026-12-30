---
polybot_auto: true
updated: 2026-12-30 00:24 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-30 00:23 UTC | 45011 checkpoints logged | 39893 graded | 9141 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9093 settled rounds observed · 1184 alerts (1152 delivered) · **299 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 179/8682 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 898
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1574 on 9093 rounds -> model sharper
3. **Simulated profit after fees:** -314.68 on 299 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.40 to +0.30
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 299 trades at the live 0.11 coefficient -340.06 · zero fee -154.12. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 591/1152 · 10s 518/1152 · 20s 405/1152 · 30s 299/1152
5. **Max drawdown:** -393.37
6. **Loop health and missing data:** 872 runs, stalls over 5s 92/1438537 loops, longest BTC price gap 1162.7s · checks with no market quote 5007/44739 (book fallback used 14486) · bad close samples 192 · undelivered alerts 32 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 299/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 299/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 705/1151 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 299 tickets at every delay (right 125/299): 5s -407.51 · 10s -414.13 · 20s -400.23 · 30s -314.68. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 292, of which right 199/292. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7103 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7055 | 65.9% | 65.3% | +0.006 | -0.005 to +0.016 | $+404.41 | NO EDGE |
| Lean (bet the side BTC is on now) | 7066 | 67.8% | 67.5% | +0.003 | -0.008 to +0.013 | $+196.59 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3477 | 45.2% | 38.6% | +0.065 | +0.050 to +0.080 | $+2263.70 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1381 | 64.2% | 50.7% | +0.134 | +0.109 to +0.159 | $+1853.86 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2102 -> **model is sharper**

## 3:30 left (7593 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7530 | 65.9% | 64.3% | +0.017 | +0.007 to +0.026 | $+1244.86 | PASSES |
| Lean (bet the side BTC is on now) | 7545 | 72.4% | 71.7% | +0.007 | -0.002 to +0.017 | $+550.61 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4268 | 38.4% | 33.4% | +0.050 | +0.037 to +0.062 | $+2123.94 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 863 | 62.6% | 50.9% | +0.117 | +0.085 to +0.148 | $+1009.16 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1846 vs market 0.1891 -> **model is sharper**

## 3:00 left (7821 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7724 | 66.0% | 63.5% | +0.025 | +0.016 to +0.035 | $+1967.47 | PASSES |
| Lean (bet the side BTC is on now) | 7740 | 75.7% | 74.9% | +0.008 | -0.001 to +0.017 | $+591.61 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4802 | 32.3% | 28.4% | +0.039 | +0.028 to +0.050 | $+1873.75 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 277 | 85.9% | 72.2% | +0.137 | +0.096 to +0.178 | $+380.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1662 vs market 0.1687 -> **model is sharper**

## 2:00 left (8683 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8156 | 61.6% | 59.3% | +0.024 | +0.016 to +0.032 | $+1929.86 | PASSES |
| Lean (bet the side BTC is on now) | 8042 | 81.7% | 79.7% | +0.021 | +0.013 to +0.029 | $+1654.61 | PASSES |
| Edge (model beats the ask by 3c+) | 6470 | 22.6% | 20.1% | +0.025 | +0.016 to +0.033 | $+1591.87 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 257 | 90.3% | 72.1% | +0.182 | +0.145 to +0.219 | $+467.97 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1308 vs market 0.1314 -> **model is sharper**

## 1:00 left (8693 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6587 | 50.3% | 47.1% | +0.032 | +0.024 to +0.039 | $+2093.82 | PASSES |
| Lean (bet the side BTC is on now) | 5524 | 86.6% | 81.5% | +0.050 | +0.042 to +0.059 | $+2781.56 | PASSES |
| Edge (model beats the ask by 3c+) | 7658 | 14.8% | 12.0% | +0.028 | +0.022 to +0.034 | $+2143.87 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0841 vs market 0.0904 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9107, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9105, bias $-1.38, sd $31.71 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9725 | 5011 | 55% | 57% |
| 60%-70% | 8830 | 5431 | 65% | 71% |
| 70%-80% | 7062 | 4871 | 75% | 83% |
| 80%-90% | 14265 | 6685 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9093 | 39713 | 0.1536 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9141 (9093 with decision logging, v16+)
- Markets with a signal: 2545
- Alerts attempted: 1184 · delivered: 1152 · delivery failed: 32
- Simulated fills (quote available, size not verified): 299
- Expired alerts: 853 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1020 markets, would have won 709, +1024.96 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 446 markets, would have won 359, +1213.81 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1097/1152 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9580 · valid comparisons: 8682
- Missing/untrusted: 192 sampling gaps (>6s hole or <20 samples), 668 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.64, typical gap $14.56, worst $559.71
- Coinbase would have named the wrong winner: 179/8682 (2.1%)
- Rounds settling within $10 of the target: 1128, wrong winner 168 (15%)
- Rounds settling within $25 of the target: 2696, wrong winner 175 (6%)
- Rounds settling within $50 of the target: 4638, wrong winner 175 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1151 (goal: 300)
- Simulated paper trades: 299 · no-trade (expired/unconfirmed): 852
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 125/299 = 42% vs break-even 45.7% (price paid + fee)
- Paper P&L after fees: -314.68 at $10 a trade · max drawdown: -393.37

## Ticket speed (measured, not assumed)

- Tickets: 1184
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 591/1151 | 560 | 0 | +710.47 |
| 10s | 518/1151 | 633 | 0 | +517.11 |
| 20s | 405/1151 | 746 | 0 | +36.93 |
| 30s | 299/1151 | 852 | 0 | -314.68 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 872 · loops: 1438537 · loops over 5s: 92 (0.01%)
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

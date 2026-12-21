---
polybot_auto: true
updated: 2026-12-21 11:11 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-21 11:04 UTC | 34005 checkpoints logged | 31252 graded | 6913 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6865 settled rounds observed · 916 alerts (897 delivered) · **235 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 146/6555 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 663
2. **Model vs market accuracy (Brier, lower is better):** model 0.1539 vs market 0.1574 on 6865 rounds -> model sharper
3. **Simulated profit after fees:** -237.19 on 235 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.53 to +0.52
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 235 trades at the live 0.11 coefficient -257.35 · zero fee -109.56. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 442/897 · 10s 393/897 · 20s 330/897 · 30s 235/897
5. **Max drawdown:** -285.32
6. **Loop health and missing data:** 657 runs, stalls over 5s 65/1083867 loops, longest BTC price gap 1162.7s · checks with no market quote 2641/33733 (book fallback used 11617) · bad close samples 151 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 235/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 235/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 551/896 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 235 tickets at every delay (right 99/235): 5s -331.03 · 10s -336.71 · 20s -322.83 · 30s -237.19. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 207, of which right 141/207. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5755 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5709 | 65.9% | 65.5% | +0.005 | -0.007 to +0.017 | $+279.86 | NO EDGE |
| Lean (bet the side BTC is on now) | 5718 | 67.9% | 67.7% | +0.003 | -0.009 to +0.015 | $+159.76 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2836 | 44.4% | 38.2% | +0.063 | +0.046 to +0.079 | $+1774.01 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1104 | 63.4% | 50.6% | +0.128 | +0.100 to +0.156 | $+1410.94 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2094 -> **model is sharper**

## 3:30 left (6095 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6035 | 65.9% | 64.5% | +0.014 | +0.003 to +0.025 | $+840.58 | PASSES |
| Lean (bet the side BTC is on now) | 6048 | 72.6% | 71.9% | +0.008 | -0.003 to +0.019 | $+461.80 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3450 | 37.5% | 32.8% | +0.047 | +0.033 to +0.061 | $+1621.19 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 663 | 63.5% | 51.1% | +0.124 | +0.088 to +0.160 | $+821.83 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1883 -> **model is sharper**

## 3:00 left (6211 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6123 | 66.1% | 63.6% | +0.024 | +0.014 to +0.035 | $+1495.46 | PASSES |
| Lean (bet the side BTC is on now) | 6138 | 75.8% | 75.2% | +0.006 | -0.004 to +0.017 | $+389.53 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3890 | 31.7% | 28.1% | +0.037 | +0.024 to +0.049 | $+1429.93 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 222 | 84.2% | 72.3% | +0.120 | +0.072 to +0.168 | $+265.92 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1682 -> **model is sharper**

## 2:00 left (6632 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6201 | 62.0% | 59.5% | +0.025 | +0.016 to +0.034 | $+1564.50 | PASSES |
| Lean (bet the side BTC is on now) | 6116 | 82.3% | 80.0% | +0.023 | +0.013 to +0.032 | $+1380.36 | PASSES |
| Edge (model beats the ask by 3c+) | 4959 | 21.8% | 19.8% | +0.019 | +0.010 to +0.029 | $+966.55 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 193 | 91.2% | 72.5% | +0.187 | +0.146 to +0.228 | $+360.39 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1286 vs market 0.1287 -> **model is sharper**

## 1:00 left (6559 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4917 | 49.6% | 46.6% | +0.030 | +0.022 to +0.039 | $+1491.39 | PASSES |
| Lean (bet the side BTC is on now) | 4103 | 86.5% | 81.6% | +0.049 | +0.039 to +0.059 | $+2018.56 | PASSES |
| Edge (model beats the ask by 3c+) | 5769 | 14.9% | 11.9% | +0.030 | +0.023 to +0.036 | $+1705.11 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0828 vs market 0.0891 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6879, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6877, bias $-1.43, sd $35.18 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7612 | 3901 | 55% | 57% |
| 60%-70% | 6953 | 4238 | 65% | 70% |
| 70%-80% | 5553 | 3788 | 75% | 83% |
| 80%-90% | 11123 | 5121 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6865 | 31072 | 0.1539 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6913 (6865 with decision logging, v16+)
- Markets with a signal: 1993
- Alerts attempted: 916 · delivered: 897 · delivery failed: 19
- Simulated fills (quote available, size not verified): 235
- Expired alerts: 662 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 811 markets, would have won 558, +769.13 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 364 markets, would have won 291, +976.43 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 38 markets, would have won 28, +40.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 846/897 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7218 · valid comparisons: 6555
- Missing/untrusted: 151 sampling gaps (>6s hole or <20 samples), 474 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.82, typical gap $16.67, worst $559.71
- Coinbase would have named the wrong winner: 146/6555 (2.2%)
- Rounds settling within $10 of the target: 774, wrong winner 135 (17%)
- Rounds settling within $25 of the target: 1898, wrong winner 142 (7%)
- Rounds settling within $50 of the target: 3317, wrong winner 142 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 896 (goal: 300)
- Simulated paper trades: 235 · no-trade (expired/unconfirmed): 661
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 99/235 = 42% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -237.19 at $10 a trade · max drawdown: -285.32

## Ticket speed (measured, not assumed)

- Tickets: 916
- Coinbase trade -> we received it: median 997 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 385)
- Decision -> Discord accepted: median 1621 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 442/896 | 454 | 0 | +487.76 |
| 10s | 393/896 | 503 | 0 | +393.66 |
| 20s | 330/896 | 566 | 0 | +97.80 |
| 30s | 235/896 | 661 | 0 | -237.19 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 657 · loops: 1083867 · loops over 5s: 65 (0.01%)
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

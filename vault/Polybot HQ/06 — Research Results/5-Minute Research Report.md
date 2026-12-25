---
polybot_auto: true
updated: 2026-12-25 06:44 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-25 06:25 UTC | 38855 checkpoints logged | 35463 graded | 7896 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7848 settled rounds observed · 1073 alerts (1049 delivered) · **270 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 155/7493 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 781
2. **Model vs market accuracy (Brier, lower is better):** model 0.1537 vs market 0.1577 on 7848 rounds -> model sharper
3. **Simulated profit after fees:** -308.52 on 270 trades of $10 · win rate 41% vs break-even 46%, 95% range per trade -2.56 to +0.28
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 270 trades at the live 0.11 coefficient -331.50 · zero fee -163.15. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 519/1049 · 10s 453/1049 · 20s 367/1049 · 30s 270/1049
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 753 runs, stalls over 5s 78/1242230 loops, longest BTC price gap 1162.7s · checks with no market quote 3279/38583 (book fallback used 13395) · bad close samples 171 · undelivered alerts 24 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 270/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 270/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 644/1048 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 270 tickets at every delay (right 112/270): 5s -398.89 · 10s -405.27 · 20s -396.47 · 30s -308.52. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 249, of which right 170/249. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6482 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6436 | 66.0% | 65.3% | +0.006 | -0.005 to +0.017 | $+394.53 | NO EDGE |
| Lean (bet the side BTC is on now) | 6445 | 67.9% | 67.5% | +0.003 | -0.008 to +0.014 | $+199.20 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3192 | 45.3% | 38.6% | +0.067 | +0.051 to +0.082 | $+2134.50 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1272 | 63.9% | 50.7% | +0.132 | +0.106 to +0.158 | $+1683.65 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2101 -> **model is sharper**

## 3:30 left (6875 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6814 | 65.9% | 64.3% | +0.016 | +0.006 to +0.027 | $+1113.17 | PASSES |
| Lean (bet the side BTC is on now) | 6827 | 72.5% | 71.8% | +0.007 | -0.003 to +0.017 | $+472.19 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3892 | 38.2% | 33.1% | +0.051 | +0.038 to +0.064 | $+1978.97 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 762 | 62.7% | 50.8% | +0.119 | +0.086 to +0.152 | $+906.39 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1888 -> **model is sharper**

## 3:00 left (7037 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6945 | 66.3% | 63.5% | +0.028 | +0.018 to +0.037 | $+1919.84 | PASSES |
| Lean (bet the side BTC is on now) | 6961 | 75.7% | 75.1% | +0.006 | -0.003 to +0.016 | $+430.38 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4360 | 32.3% | 28.3% | +0.040 | +0.028 to +0.052 | $+1737.82 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 253 | 85.4% | 72.2% | +0.132 | +0.088 to +0.176 | $+334.05 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1684 -> **model is sharper**

## 2:00 left (7572 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7102 | 62.0% | 59.4% | +0.026 | +0.017 to +0.034 | $+1811.26 | PASSES |
| Lean (bet the side BTC is on now) | 7004 | 82.2% | 79.8% | +0.024 | +0.015 to +0.032 | $+1654.08 | PASSES |
| Edge (model beats the ask by 3c+) | 5644 | 22.1% | 20.0% | +0.022 | +0.013 to +0.030 | $+1225.70 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 214 | 90.7% | 72.4% | +0.183 | +0.143 to +0.222 | $+391.37 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1290 vs market 0.1298 -> **model is sharper**

## 1:00 left (7497 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5646 | 50.0% | 47.0% | +0.031 | +0.023 to +0.039 | $+1723.76 | PASSES |
| Lean (bet the side BTC is on now) | 4721 | 86.7% | 81.7% | +0.050 | +0.040 to +0.059 | $+2351.55 | PASSES |
| Edge (model beats the ask by 3c+) | 6593 | 14.8% | 11.9% | +0.029 | +0.023 to +0.035 | $+1919.24 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0830 vs market 0.0894 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7862, bias $-0.00, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7860, bias $-1.49, sd $33.56 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8662 | 4436 | 55% | 57% |
| 60%-70% | 7872 | 4820 | 65% | 71% |
| 70%-80% | 6274 | 4294 | 75% | 83% |
| 80%-90% | 12644 | 5836 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7848 | 35283 | 0.1537 | 0.1577 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7896 (7848 with decision logging, v16+)
- Markets with a signal: 2292
- Alerts attempted: 1073 · delivered: 1049 · delivery failed: 24
- Simulated fills (quote available, size not verified): 270
- Expired alerts: 779 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 919 markets, would have won 633, +873.45 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 402 markets, would have won 321, +1084.39 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 7 markets, would have won 3, -5.16 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 49 markets, would have won 39, +79.18 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 994/1049 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8274 · valid comparisons: 7493
- Missing/untrusted: 171 sampling gaps (>6s hole or <20 samples), 572 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.82, typical gap $15.62, worst $559.71
- Coinbase would have named the wrong winner: 155/7493 (2.1%)
- Rounds settling within $10 of the target: 884, wrong winner 144 (16%)
- Rounds settling within $25 of the target: 2206, wrong winner 151 (7%)
- Rounds settling within $50 of the target: 3858, wrong winner 151 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1048 (goal: 300)
- Simulated paper trades: 270 · no-trade (expired/unconfirmed): 778
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 112/270 = 41% vs break-even 45.5% (price paid + fee)
- Paper P&L after fees: -308.52 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1073
- Coinbase trade -> we received it: median 1005 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1615 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 519/1048 | 529 | 0 | +580.23 |
| 10s | 453/1048 | 595 | 0 | +424.14 |
| 20s | 367/1048 | 681 | 0 | +21.34 |
| 30s | 270/1048 | 778 | 0 | -308.52 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 753 · loops: 1242230 · loops over 5s: 78 (0.01%)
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

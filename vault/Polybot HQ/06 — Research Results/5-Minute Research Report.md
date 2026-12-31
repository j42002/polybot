---
polybot_auto: true
updated: 2026-12-31 17:23 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-31 17:22 UTC | 47256 checkpoints logged | 41653 graded | 9593 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9545 settled rounds observed · 1237 alerts (1202 delivered) · **309 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 184/9118 valid rounds (2.0%) where Coinbase points at the wrong winner · missing 935
2. **Model vs market accuracy (Brier, lower is better):** model 0.1532 vs market 0.1570 on 9545 rounds -> model sharper
3. **Simulated profit after fees:** -335.59 on 309 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.41 to +0.24
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 309 trades at the live 0.11 coefficient -361.86 · zero fee -169.46. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 621/1202 · 10s 543/1202 · 20s 415/1202 · 30s 309/1202
5. **Max drawdown:** -393.37
6. **Loop health and missing data:** 915 runs, stalls over 5s 97/1509469 loops, longest BTC price gap 1162.7s · checks with no market quote 5491/46984 (book fallback used 14994) · bad close samples 198 · undelivered alerts 35 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 309/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 309/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 732/1201 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 309 tickets at every delay (right 129/309): 5s -427.28 · 10s -435.72 · 20s -423.48 · 30s -335.59. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 312, of which right 209/312. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7384 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7336 | 66.0% | 65.3% | +0.007 | -0.003 to +0.017 | $+511.23 | NO EDGE |
| Lean (bet the side BTC is on now) | 7347 | 68.0% | 67.6% | +0.004 | -0.006 to +0.015 | $+307.08 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3607 | 45.2% | 38.6% | +0.066 | +0.051 to +0.080 | $+2367.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1432 | 64.2% | 50.7% | +0.135 | +0.110 to +0.159 | $+1927.02 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2096 -> **model is sharper**

## 3:30 left (7899 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7835 | 65.7% | 64.2% | +0.015 | +0.006 to +0.025 | $+1200.56 | PASSES |
| Lean (bet the side BTC is on now) | 7850 | 72.4% | 71.7% | +0.007 | -0.002 to +0.017 | $+578.59 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4434 | 38.2% | 33.4% | +0.048 | +0.036 to +0.061 | $+2140.29 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 901 | 62.3% | 51.0% | +0.113 | +0.082 to +0.144 | $+1017.67 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1886 -> **model is sharper**

## 3:00 left (8143 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8043 | 65.9% | 63.5% | +0.024 | +0.015 to +0.033 | $+1911.97 | PASSES |
| Lean (bet the side BTC is on now) | 8057 | 75.7% | 74.9% | +0.008 | -0.001 to +0.017 | $+632.06 | NO EDGE |
| Edge (model beats the ask by 3c+) | 5011 | 32.3% | 28.4% | +0.039 | +0.028 to +0.050 | $+1950.76 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 290 | 85.5% | 72.2% | +0.133 | +0.093 to +0.174 | $+386.44 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1686 -> **model is sharper**

## 2:00 left (9101 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8534 | 61.7% | 59.2% | +0.025 | +0.017 to +0.032 | $+2109.81 | PASSES |
| Lean (bet the side BTC is on now) | 8410 | 81.7% | 79.6% | +0.020 | +0.012 to +0.028 | $+1705.20 | PASSES |
| Edge (model beats the ask by 3c+) | 6788 | 22.5% | 20.0% | +0.025 | +0.017 to +0.033 | $+1690.58 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 268 | 90.7% | 72.1% | +0.186 | +0.151 to +0.221 | $+498.33 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1304 vs market 0.1312 -> **model is sharper**

## 1:00 left (9126 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6904 | 50.4% | 47.2% | +0.032 | +0.025 to +0.039 | $+2211.43 | PASSES |
| Lean (bet the side BTC is on now) | 5789 | 86.5% | 81.4% | +0.052 | +0.043 to +0.060 | $+2984.35 | PASSES |
| Edge (model beats the ask by 3c+) | 8040 | 14.8% | 11.9% | +0.028 | +0.023 to +0.034 | $+2263.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0840 vs market 0.0904 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9559, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9557, bias $-1.35, sd $31.22 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 10131 | 5232 | 55% | 57% |
| 60%-70% | 9170 | 5641 | 65% | 71% |
| 70%-80% | 7394 | 5104 | 75% | 83% |
| 80%-90% | 14947 | 7010 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9545 | 41473 | 0.1532 | 0.157 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9593 (9545 with decision logging, v16+)
- Markets with a signal: 2650
- Alerts attempted: 1237 · delivered: 1202 · delivery failed: 35
- Simulated fills (quote available, size not verified): 309
- Expired alerts: 893 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1069 markets, would have won 744, +1074.73 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 455 markets, would have won 367, +1247.74 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1144/1202 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 10053 · valid comparisons: 9118
- Missing/untrusted: 198 sampling gaps (>6s hole or <20 samples), 699 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.59, typical gap $14.22, worst $559.71
- Coinbase would have named the wrong winner: 184/9118 (2.0%)
- Rounds settling within $10 of the target: 1186, wrong winner 173 (15%)
- Rounds settling within $25 of the target: 2823, wrong winner 180 (6%)
- Rounds settling within $50 of the target: 4874, wrong winner 180 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1201 (goal: 300)
- Simulated paper trades: 309 · no-trade (expired/unconfirmed): 892
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 129/309 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -335.59 at $10 a trade · max drawdown: -393.37

## Ticket speed (measured, not assumed)

- Tickets: 1237
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 614)
- Decision -> Discord accepted: median 1613 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 621/1201 | 580 | 0 | +666.41 |
| 10s | 543/1201 | 658 | 0 | +491.58 |
| 20s | 415/1201 | 786 | 0 | +13.68 |
| 30s | 309/1201 | 892 | 0 | -335.59 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 915 · loops: 1509469 · loops over 5s: 97 (0.01%)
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

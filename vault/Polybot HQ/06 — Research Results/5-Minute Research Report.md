---
polybot_auto: true
updated: 2026-12-20 05:38 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-20 05:02 UTC | 32381 checkpoints logged | 29911 graded | 6582 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6534 settled rounds observed · 866 alerts (850 delivered) · **226 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 140/6238 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 639
2. **Model vs market accuracy (Brier, lower is better):** model 0.1539 vs market 0.1574 on 6534 rounds -> model sharper
3. **Simulated profit after fees:** -203.45 on 226 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.46 to +0.66
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 226 trades at the live 0.11 coefficient -222.95 · zero fee -79.94. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 425/850 · 10s 382/850 · 20s 321/850 · 30s 226/850
5. **Max drawdown:** -263.51
6. **Loop health and missing data:** 626 runs, stalls over 5s 61/1032734 loops, longest BTC price gap 1162.7s · checks with no market quote 2358/32109 (book fallback used 11208) · bad close samples 146 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 226/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 226/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 521/849 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 226 tickets at every delay (right 96/226): 5s -289.84 · 10s -295.48 · 20s -289.09 · 30s -203.45. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 199, of which right 138/199. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5534 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5489 | 65.9% | 65.6% | +0.003 | -0.009 to +0.015 | $+166.10 | NO EDGE |
| Lean (bet the side BTC is on now) | 5497 | 67.9% | 67.8% | +0.001 | -0.011 to +0.013 | $+60.29 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2709 | 44.1% | 38.0% | +0.061 | +0.044 to +0.078 | $+1648.52 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1044 | 63.3% | 50.6% | +0.127 | +0.098 to +0.156 | $+1325.57 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2089 -> **model is sharper**

## 3:30 left (5860 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5801 | 65.8% | 64.6% | +0.012 | +0.001 to +0.023 | $+691.96 | PASSES |
| Lean (bet the side BTC is on now) | 5813 | 72.7% | 72.0% | +0.007 | -0.004 to +0.018 | $+385.82 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3322 | 37.2% | 32.6% | +0.045 | +0.031 to +0.060 | $+1509.76 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 632 | 63.1% | 51.1% | +0.121 | +0.084 to +0.157 | $+763.01 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1842 vs market 0.1880 -> **model is sharper**

## 3:00 left (5964 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5877 | 66.2% | 63.7% | +0.025 | +0.014 to +0.035 | $+1449.75 | PASSES |
| Lean (bet the side BTC is on now) | 5891 | 75.8% | 75.4% | +0.004 | -0.007 to +0.014 | $+233.10 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3742 | 31.7% | 27.9% | +0.038 | +0.026 to +0.051 | $+1433.20 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 217 | 84.3% | 72.2% | +0.121 | +0.072 to +0.170 | $+263.06 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1684 -> **model is sharper**

## 2:00 left (6309 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5888 | 61.9% | 59.5% | +0.025 | +0.015 to +0.034 | $+1452.28 | PASSES |
| Lean (bet the side BTC is on now) | 5808 | 82.3% | 80.1% | +0.022 | +0.012 to +0.031 | $+1248.90 | PASSES |
| Edge (model beats the ask by 3c+) | 4731 | 21.7% | 19.6% | +0.021 | +0.012 to +0.031 | $+997.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 178 | 91.0% | 72.7% | +0.184 | +0.141 to +0.226 | $+326.70 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1283 vs market 0.1286 -> **model is sharper**

## 1:00 left (6244 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4660 | 49.5% | 46.5% | +0.030 | +0.021 to +0.039 | $+1403.53 | PASSES |
| Lean (bet the side BTC is on now) | 3885 | 86.6% | 81.7% | +0.049 | +0.039 to +0.060 | $+1916.68 | PASSES |
| Edge (model beats the ask by 3c+) | 5504 | 14.8% | 11.9% | +0.030 | +0.023 to +0.036 | $+1633.90 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0824 vs market 0.0888 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6548, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6546, bias $-1.66, sd $35.25 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7222 | 3710 | 55% | 57% |
| 60%-70% | 6677 | 4053 | 65% | 70% |
| 70%-80% | 5325 | 3624 | 75% | 83% |
| 80%-90% | 10676 | 4900 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6534 | 29731 | 0.1539 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6582 (6534 with decision logging, v16+)
- Markets with a signal: 1889
- Alerts attempted: 866 · delivered: 850 · delivery failed: 16
- Simulated fills (quote available, size not verified): 226
- Expired alerts: 624 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 776 markets, would have won 534, +736.89 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 339 markets, would have won 270, +902.43 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 37 markets, would have won 27, +37.01 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 799/850 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6877 · valid comparisons: 6238
- Missing/untrusted: 146 sampling gaps (>6s hole or <20 samples), 455 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.94, typical gap $17.06, worst $559.71
- Coinbase would have named the wrong winner: 140/6238 (2.2%)
- Rounds settling within $10 of the target: 721, wrong winner 129 (18%)
- Rounds settling within $25 of the target: 1765, wrong winner 136 (8%)
- Rounds settling within $50 of the target: 3108, wrong winner 136 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 849 (goal: 300)
- Simulated paper trades: 226 · no-trade (expired/unconfirmed): 623
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 96/226 = 42% vs break-even 44.7% (price paid + fee)
- Paper P&L after fees: -203.45 at $10 a trade · max drawdown: -263.51

## Ticket speed (measured, not assumed)

- Tickets: 866
- Coinbase trade -> we received it: median 997 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 385)
- Decision -> Discord accepted: median 1622 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 425/849 | 424 | 0 | +548.60 |
| 10s | 382/849 | 467 | 0 | +455.60 |
| 20s | 321/849 | 528 | 0 | +131.54 |
| 30s | 226/849 | 623 | 0 | -203.45 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 626 · loops: 1032734 · loops over 5s: 61 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

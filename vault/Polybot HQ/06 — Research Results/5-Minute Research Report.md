---
polybot_auto: true
updated: 2026-12-20 19:34 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-20 19:19 UTC | 33165 checkpoints logged | 30495 graded | 6740 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6692 settled rounds observed · 891 alerts (872 delivered) · **228 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 141/6392 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 650
2. **Model vs market accuracy (Brier, lower is better):** model 0.1538 vs market 0.1573 on 6692 rounds -> model sharper
3. **Simulated profit after fees:** -224.34 on 228 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.54 to +0.57
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 228 trades at the live 0.11 coefficient -243.99 · zero fee -99.94. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 434/872 · 10s 387/872 · 20s 324/872 · 30s 229/872
5. **Max drawdown:** -272.47
6. **Loop health and missing data:** 641 runs, stalls over 5s 65/1057468 loops, longest BTC price gap 1162.7s · checks with no market quote 2558/32893 (book fallback used 11347) · bad close samples 148 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 228/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 228/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 535/870 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 228 tickets at every delay (right 96/228): 5s -310.73 · 10s -316.37 · 20s -309.98 · 30s -224.34. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 205, of which right 141/205. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5617 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5572 | 65.8% | 65.5% | +0.003 | -0.009 to +0.015 | $+161.61 | NO EDGE |
| Lean (bet the side BTC is on now) | 5580 | 67.9% | 67.8% | +0.002 | -0.010 to +0.013 | $+84.22 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2758 | 44.2% | 38.1% | +0.061 | +0.045 to +0.078 | $+1691.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1066 | 63.1% | 50.5% | +0.126 | +0.097 to +0.154 | $+1342.22 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2092 -> **model is sharper**

## 3:30 left (5952 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5892 | 65.8% | 64.5% | +0.013 | +0.002 to +0.024 | $+751.78 | PASSES |
| Lean (bet the side BTC is on now) | 5905 | 72.7% | 71.9% | +0.008 | -0.003 to +0.019 | $+458.47 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3376 | 37.5% | 32.8% | +0.047 | +0.033 to +0.062 | $+1601.57 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 647 | 63.7% | 51.1% | +0.126 | +0.090 to +0.162 | $+812.80 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1883 -> **model is sharper**

## 3:00 left (6065 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5978 | 66.1% | 63.7% | +0.024 | +0.014 to +0.034 | $+1443.82 | PASSES |
| Lean (bet the side BTC is on now) | 5992 | 75.8% | 75.3% | +0.004 | -0.006 to +0.015 | $+267.38 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3799 | 31.7% | 27.9% | +0.038 | +0.025 to +0.050 | $+1440.03 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 218 | 84.4% | 72.2% | +0.122 | +0.073 to +0.171 | $+265.96 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1682 -> **model is sharper**

## 2:00 left (6465 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6040 | 62.0% | 59.4% | +0.026 | +0.017 to +0.035 | $+1553.39 | PASSES |
| Lean (bet the side BTC is on now) | 5955 | 82.3% | 80.0% | +0.022 | +0.013 to +0.032 | $+1330.72 | PASSES |
| Edge (model beats the ask by 3c+) | 4834 | 21.8% | 19.7% | +0.021 | +0.012 to +0.030 | $+1020.43 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 184 | 91.3% | 72.5% | +0.188 | +0.146 to +0.229 | $+345.14 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1283 vs market 0.1288 -> **model is sharper**

## 1:00 left (6396 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4791 | 49.6% | 46.6% | +0.030 | +0.022 to +0.039 | $+1447.95 | PASSES |
| Lean (bet the side BTC is on now) | 3997 | 86.7% | 81.7% | +0.050 | +0.039 to +0.060 | $+1984.47 | PASSES |
| Edge (model beats the ask by 3c+) | 5627 | 14.8% | 11.9% | +0.029 | +0.023 to +0.036 | $+1651.44 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0825 vs market 0.0887 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6706, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6704, bias $-1.49, sd $35.53 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7381 | 3796 | 55% | 57% |
| 60%-70% | 6797 | 4134 | 65% | 70% |
| 70%-80% | 5416 | 3694 | 75% | 83% |
| 80%-90% | 10890 | 5008 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6692 | 30315 | 0.1538 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6740 (6692 with decision logging, v16+)
- Markets with a signal: 1932
- Alerts attempted: 891 · delivered: 872 · delivery failed: 19
- Simulated fills (quote available, size not verified): 229
- Expired alerts: 643 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 787 markets, would have won 542, +757.16 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 348 markets, would have won 277, +925.43 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 37 markets, would have won 27, +37.01 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 821/872 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7042 · valid comparisons: 6392
- Missing/untrusted: 148 sampling gaps (>6s hole or <20 samples), 464 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.85, typical gap $16.87, worst $559.71
- Coinbase would have named the wrong winner: 141/6392 (2.2%)
- Rounds settling within $10 of the target: 752, wrong winner 130 (17%)
- Rounds settling within $25 of the target: 1840, wrong winner 137 (7%)
- Rounds settling within $50 of the target: 3217, wrong winner 137 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 870 (goal: 300)
- Simulated paper trades: 228 · no-trade (expired/unconfirmed): 642
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 96/228 = 42% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -224.34 at $10 a trade · max drawdown: -272.47

## Ticket speed (measured, not assumed)

- Tickets: 891
- Coinbase trade -> we received it: median 996 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 67 ms (worst 385)
- Decision -> Discord accepted: median 1622 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 433/870 | 437 | 0 | +529.10 |
| 10s | 386/870 | 484 | 0 | +414.00 |
| 20s | 323/870 | 547 | 0 | +110.65 |
| 30s | 228/870 | 642 | 0 | -224.34 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 641 · loops: 1057468 · loops over 5s: 65 (0.01%)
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

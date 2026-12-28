---
polybot_auto: true
updated: 2026-12-28 07:59 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-28 07:44 UTC | 42821 checkpoints logged | 38403 graded | 8697 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8649 settled rounds observed · 1147 alerts (1119 delivered) · **286 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 170/8259 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 860
2. **Model vs market accuracy (Brier, lower is better):** model 0.1538 vs market 0.1573 on 8649 rounds -> model sharper
3. **Simulated profit after fees:** -308.82 on 286 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.46 to +0.30
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 286 trades at the live 0.11 coefficient -333.16 · zero fee -154.95. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 570/1119 · 10s 498/1119 · 20s 390/1119 · 30s 286/1119
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 830 runs, stalls over 5s 86/1369256 loops, longest BTC price gap 1162.7s · checks with no market quote 4309/42549 (book fallback used 14134) · bad close samples 184 · undelivered alerts 28 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 286/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 286/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 688/1118 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 286 tickets at every delay (right 119/286): 5s -407.30 · 10s -413.92 · 20s -396.59 · 30s -308.82. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 284, of which right 194/284. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6914 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6867 | 66.0% | 65.4% | +0.006 | -0.004 to +0.017 | $+443.97 | NO EDGE |
| Lean (bet the side BTC is on now) | 6877 | 67.9% | 67.6% | +0.003 | -0.008 to +0.014 | $+212.31 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3388 | 45.2% | 38.6% | +0.066 | +0.051 to +0.081 | $+2233.16 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1345 | 64.2% | 50.8% | +0.134 | +0.109 to +0.159 | $+1798.82 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2101 -> **model is sharper**

## 3:30 left (7367 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7304 | 65.9% | 64.2% | +0.017 | +0.007 to +0.026 | $+1210.07 | PASSES |
| Lean (bet the side BTC is on now) | 7319 | 72.5% | 71.7% | +0.008 | -0.002 to +0.018 | $+590.39 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4147 | 38.2% | 33.4% | +0.049 | +0.036 to +0.062 | $+2028.12 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 833 | 62.5% | 50.9% | +0.117 | +0.085 to +0.149 | $+973.35 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1887 -> **model is sharper**

## 3:00 left (7568 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7473 | 66.1% | 63.5% | +0.026 | +0.017 to +0.035 | $+1950.04 | PASSES |
| Lean (bet the side BTC is on now) | 7489 | 75.7% | 74.9% | +0.007 | -0.002 to +0.016 | $+540.12 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4663 | 32.1% | 28.4% | +0.037 | +0.026 to +0.048 | $+1729.21 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 271 | 85.6% | 72.1% | +0.135 | +0.093 to +0.177 | $+365.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1664 vs market 0.1686 -> **model is sharper**

## 2:00 left (8287 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7783 | 61.9% | 59.5% | +0.024 | +0.016 to +0.032 | $+1884.71 | PASSES |
| Lean (bet the side BTC is on now) | 7678 | 81.8% | 79.7% | +0.021 | +0.013 to +0.029 | $+1622.52 | PASSES |
| Edge (model beats the ask by 3c+) | 6158 | 22.4% | 20.1% | +0.023 | +0.015 to +0.031 | $+1415.03 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 243 | 90.1% | 72.2% | +0.179 | +0.141 to +0.217 | $+435.24 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1305 vs market 0.1308 -> **model is sharper**

## 1:00 left (8267 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6265 | 50.4% | 47.3% | +0.031 | +0.024 to +0.039 | $+1947.62 | PASSES |
| Lean (bet the side BTC is on now) | 5251 | 86.8% | 81.7% | +0.051 | +0.042 to +0.060 | $+2669.96 | PASSES |
| Edge (model beats the ask by 3c+) | 7279 | 14.6% | 11.9% | +0.027 | +0.021 to +0.033 | $+1952.79 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0835 vs market 0.0890 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8663, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=8661, bias $-1.35, sd $32.33 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9387 | 4819 | 55% | 57% |
| 60%-70% | 8523 | 5230 | 65% | 71% |
| 70%-80% | 6816 | 4687 | 75% | 83% |
| 80%-90% | 13666 | 6380 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8649 | 38223 | 0.1538 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8697 (8649 with decision logging, v16+)
- Markets with a signal: 2465
- Alerts attempted: 1147 · delivered: 1119 · delivery failed: 28
- Simulated fills (quote available, size not verified): 286
- Expired alerts: 833 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 987 markets, would have won 682, +954.03 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 434 markets, would have won 348, +1172.63 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 56 markets, would have won 46, +101.88 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1064/1119 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9119 · valid comparisons: 8259
- Missing/untrusted: 184 sampling gaps (>6s hole or <20 samples), 638 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.62, typical gap $14.91, worst $559.71
- Coinbase would have named the wrong winner: 170/8259 (2.1%)
- Rounds settling within $10 of the target: 1041, wrong winner 159 (15%)
- Rounds settling within $25 of the target: 2525, wrong winner 166 (7%)
- Rounds settling within $50 of the target: 4370, wrong winner 166 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1118 (goal: 300)
- Simulated paper trades: 286 · no-trade (expired/unconfirmed): 832
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 119/286 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -308.82 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1147
- Coinbase trade -> we received it: median 1002 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1614 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 570/1118 | 548 | 0 | +697.32 |
| 10s | 498/1118 | 620 | 0 | +512.04 |
| 20s | 390/1118 | 728 | 0 | +23.38 |
| 30s | 286/1118 | 832 | 0 | -308.82 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 830 · loops: 1369256 · loops over 5s: 86 (0.01%)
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

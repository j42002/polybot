---
polybot_auto: true
updated: 2026-12-23 10:53 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-23 10:38 UTC | 36562 checkpoints logged | 33362 graded | 7430 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7382 settled rounds observed · 986 alerts (967 delivered) · **253 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 149/7048 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 720
2. **Model vs market accuracy (Brier, lower is better):** model 0.1537 vs market 0.1575 on 7382 rounds -> model sharper
3. **Simulated profit after fees:** -289.88 on 253 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.61 to +0.32
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 253 trades at the live 0.11 coefficient -311.58 · zero fee -152.64. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 484/967 · 10s 421/967 · 20s 350/967 · 30s 253/967
5. **Max drawdown:** -374.55
6. **Loop health and missing data:** 707 runs, stalls over 5s 67/1166361 loops, longest BTC price gap 1162.7s · checks with no market quote 3091/36290 (book fallback used 12366) · bad close samples 162 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 253/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 253/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 593/966 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 253 tickets at every delay (right 105/253): 5s -389.93 · 10s -396.33 · 20s -377.83 · 30s -289.88. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 231, of which right 157/231. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6098 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6052 | 65.9% | 65.4% | +0.005 | -0.006 to +0.017 | $+318.97 | NO EDGE |
| Lean (bet the side BTC is on now) | 6061 | 67.9% | 67.6% | +0.003 | -0.008 to +0.015 | $+193.05 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2990 | 45.1% | 38.4% | +0.067 | +0.051 to +0.083 | $+1989.32 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1182 | 63.7% | 50.7% | +0.130 | +0.103 to +0.157 | $+1538.22 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2098 -> **model is sharper**

## 3:30 left (6467 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6406 | 65.9% | 64.3% | +0.015 | +0.005 to +0.026 | $+980.34 | PASSES |
| Lean (bet the side BTC is on now) | 6419 | 72.5% | 71.8% | +0.007 | -0.003 to +0.018 | $+456.92 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3658 | 37.9% | 33.0% | +0.049 | +0.035 to +0.062 | $+1779.65 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 706 | 62.9% | 50.9% | +0.119 | +0.085 to +0.154 | $+843.05 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1887 -> **model is sharper**

## 3:00 left (6612 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6522 | 66.2% | 63.6% | +0.026 | +0.016 to +0.036 | $+1702.26 | PASSES |
| Lean (bet the side BTC is on now) | 6538 | 75.7% | 75.1% | +0.006 | -0.004 to +0.016 | $+403.38 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4109 | 32.1% | 28.3% | +0.039 | +0.027 to +0.051 | $+1590.53 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 241 | 85.1% | 72.3% | +0.128 | +0.082 to +0.173 | $+307.31 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1683 -> **model is sharper**

## 2:00 left (7130 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6677 | 62.1% | 59.5% | +0.026 | +0.018 to +0.035 | $+1756.55 | PASSES |
| Lean (bet the side BTC is on now) | 6587 | 82.2% | 79.9% | +0.023 | +0.014 to +0.032 | $+1512.58 | PASSES |
| Edge (model beats the ask by 3c+) | 5326 | 22.1% | 19.9% | +0.021 | +0.012 to +0.030 | $+1125.56 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 206 | 91.3% | 72.5% | +0.188 | +0.148 to +0.227 | $+386.62 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1290 vs market 0.1297 -> **model is sharper**

## 1:00 left (7055 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5304 | 49.9% | 46.8% | +0.031 | +0.023 to +0.039 | $+1656.11 | PASSES |
| Lean (bet the side BTC is on now) | 4435 | 86.7% | 81.6% | +0.051 | +0.041 to +0.061 | $+2257.97 | PASSES |
| Edge (model beats the ask by 3c+) | 6198 | 14.9% | 12.0% | +0.029 | +0.023 to +0.036 | $+1810.10 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0828 vs market 0.0892 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7396, bias $-0.00, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7394, bias $-1.45, sd $34.28 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8115 | 4167 | 55% | 57% |
| 60%-70% | 7414 | 4538 | 65% | 71% |
| 70%-80% | 5933 | 4057 | 75% | 83% |
| 80%-90% | 11889 | 5494 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7382 | 33182 | 0.1537 | 0.1575 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7430 (7382 with decision logging, v16+)
- Markets with a signal: 2137
- Alerts attempted: 986 · delivered: 967 · delivery failed: 19
- Simulated fills (quote available, size not verified): 253
- Expired alerts: 714 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 868 markets, would have won 599, +825.32 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 380 markets, would have won 305, +1034.10 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 6 markets, would have won 2, -11.45 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 45 markets, would have won 35, +65.05 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 915/967 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7768 · valid comparisons: 7048
- Missing/untrusted: 162 sampling gaps (>6s hole or <20 samples), 520 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.77, typical gap $16.09, worst $559.71
- Coinbase would have named the wrong winner: 149/7048 (2.1%)
- Rounds settling within $10 of the target: 844, wrong winner 138 (16%)
- Rounds settling within $25 of the target: 2061, wrong winner 145 (7%)
- Rounds settling within $50 of the target: 3600, wrong winner 145 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 966 (goal: 300)
- Simulated paper trades: 253 · no-trade (expired/unconfirmed): 713
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 105/253 = 42% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -289.88 at $10 a trade · max drawdown: -374.55

## Ticket speed (measured, not assumed)

- Tickets: 986
- Coinbase trade -> we received it: median 1000 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 484/966 | 482 | 0 | +497.59 |
| 10s | 421/966 | 545 | 0 | +351.08 |
| 20s | 350/966 | 616 | 0 | +39.98 |
| 30s | 253/966 | 713 | 0 | -289.88 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 707 · loops: 1166361 · loops over 5s: 67 (0.01%)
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

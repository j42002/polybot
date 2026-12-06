---
polybot_auto: true
updated: 2026-12-06 08:09 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-06 07:56 UTC | 14535 checkpoints logged | 13982 graded | 2958 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2910 settled rounds observed · 453 alerts (446 delivered) · **122 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 83/2809 valid rounds (3.0%) where Coinbase points at the wrong winner · missing 210
2. **Model vs market accuracy (Brier, lower is better):** model 0.1553 vs market 0.1584 on 2910 rounds -> model sharper
3. **Simulated profit after fees:** -163.64 on 122 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.39 to +0.70
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 122 trades at the live 0.11 coefficient -174.04 · zero fee -97.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 208/446 · 10s 196/446 · 20s 167/446 · 30s 122/446
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 275 runs, stalls over 5s 23/453677 loops, longest BTC price gap 21.8s · checks with no market quote 439/14263 (book fallback used 5681) · bad close samples 58 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 122/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 122/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 266/445 delivered alerts (60%) vs average break-even 50% at the alert price.
- Same 122 tickets at every delay (right 51/122): 5s -179.69 · 10s -184.89 · 20s -169.64 · 30s -163.64. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 86, of which right 59/86. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2670 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2658 | 67.0% | 65.3% | +0.017 | -0.001 to +0.034 | $+439.66 | NO EDGE |
| Lean (bet the side BTC is on now) | 2661 | 68.0% | 67.5% | +0.005 | -0.012 to +0.023 | $+137.56 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1372 | 45.8% | 39.0% | +0.067 | +0.044 to +0.091 | $+922.83 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 579 | 62.7% | 50.7% | +0.120 | +0.081 to +0.159 | $+692.25 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2105 -> **model is sharper**

## 3:30 left (2824 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2803 | 65.8% | 64.3% | +0.016 | -0.000 to +0.032 | $+440.00 | NO EDGE |
| Lean (bet the side BTC is on now) | 2809 | 72.7% | 71.6% | +0.011 | -0.005 to +0.027 | $+302.47 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1638 | 38.0% | 33.5% | +0.045 | +0.024 to +0.065 | $+735.82 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 320 | 61.3% | 51.2% | +0.101 | +0.049 to +0.153 | $+322.83 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1880 -> **model is sharper**

## 3:00 left (2846 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2813 | 67.3% | 63.9% | +0.034 | +0.019 to +0.049 | $+951.61 | PASSES |
| Lean (bet the side BTC is on now) | 2816 | 75.9% | 75.2% | +0.007 | -0.008 to +0.022 | $+203.93 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1817 | 32.2% | 28.8% | +0.034 | +0.016 to +0.052 | $+617.52 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 123 | 87.0% | 72.1% | +0.149 | +0.088 to +0.209 | $+183.06 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1646 vs market 0.1669 -> **model is sharper**

## 2:00 left (2841 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2641 | 60.7% | 59.3% | +0.014 | +0.001 to +0.028 | $+375.93 | PASSES |
| Lean (bet the side BTC is on now) | 2592 | 81.9% | 80.2% | +0.017 | +0.003 to +0.031 | $+429.03 | PASSES |
| Edge (model beats the ask by 3c+) | 2151 | 20.6% | 19.6% | +0.010 | -0.003 to +0.024 | $+222.14 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 78 | 88.5% | 72.6% | +0.159 | +0.087 to +0.231 | $+124.02 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1290 vs market 0.1275 -> **market is sharper**

## 1:00 left (2801 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2058 | 49.5% | 46.3% | +0.032 | +0.019 to +0.045 | $+659.84 | PASSES |
| Lean (bet the side BTC is on now) | 1696 | 86.3% | 81.5% | +0.047 | +0.031 to +0.063 | $+802.66 | PASSES |
| Edge (model beats the ask by 3c+) | 2490 | 14.5% | 11.8% | +0.027 | +0.017 to +0.037 | $+676.97 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0833 vs market 0.0886 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2953, bias $-0.01, sd $0.30 (set BASIS_SD near 0)
- spot at open: n=2952, bias $-4.97, sd $39.03 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3399 | 1729 | 55% | 57% |
| 60%-70% | 3076 | 1860 | 65% | 71% |
| 70%-80% | 2532 | 1681 | 75% | 82% |
| 80%-90% | 4964 | 2206 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2910 | 13802 | 0.1553 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2958 (2910 with decision logging, v16+)
- Markets with a signal: 995
- Alerts attempted: 453 · delivered: 446 · delivery failed: 7
- Simulated fills (quote available, size not verified): 122
- Expired alerts: 324 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 392 markets, would have won 263, +301.02 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 201 markets, would have won 158, +530.46 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 19 markets, would have won 13, +14.66 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 407/446 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3019 · valid comparisons: 2809
- Missing/untrusted: 58 sampling gaps (>6s hole or <20 samples), 144 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.42, typical gap $8.83, worst $359.05
- Coinbase would have named the wrong winner: 83/2809 (3.0%)
- Rounds settling within $10 of the target: 307, wrong winner 77 (25%)
- Rounds settling within $25 of the target: 763, wrong winner 83 (11%)
- Rounds settling within $50 of the target: 1335, wrong winner 83 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 445 (goal: 300)
- Simulated paper trades: 122 · no-trade (expired/unconfirmed): 323
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 51/122 = 42% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -163.64 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 453
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1577 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 208/445 | 237 | 0 | +157.10 |
| 10s | 196/445 | 249 | 0 | +125.36 |
| 20s | 167/445 | 278 | 0 | +0.52 |
| 30s | 122/445 | 323 | 0 | -163.64 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 275 · loops: 453677 · loops over 5s: 23 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

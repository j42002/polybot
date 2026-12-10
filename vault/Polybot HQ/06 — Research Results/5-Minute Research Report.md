---
polybot_auto: true
updated: 2026-12-10 07:47 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-10 07:44 UTC | 19810 checkpoints logged | 19091 graded | 4036 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3988 settled rounds observed · 608 alerts (600 delivered) · **155 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 94/3811 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 319
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1582 on 3988 rounds -> model sharper
3. **Simulated profit after fees:** -179.11 on 155 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.00 to +0.69
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 155 trades at the live 0.11 coefficient -192.44 · zero fee -94.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 269/600 · 10s 249/600 · 20s 212/600 · 30s 155/600
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 376 runs, stalls over 5s 33/620307 loops, longest BTC price gap 21.8s · checks with no market quote 606/19538 (book fallback used 7495) · bad close samples 78 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 155/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 155/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 366/599 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 155 tickets at every delay (right 65/155): 5s -218.17 · 10s -225.96 · 20s -213.28 · 30s -179.11. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 114, of which right 80/114. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3647 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3610 | 66.1% | 65.5% | +0.007 | -0.008 to +0.022 | $+241.22 | NO EDGE |
| Lean (bet the side BTC is on now) | 3613 | 67.9% | 67.6% | +0.002 | -0.012 to +0.017 | $+90.16 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1840 | 44.9% | 38.2% | +0.067 | +0.046 to +0.087 | $+1229.20 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 731 | 63.2% | 50.6% | +0.126 | +0.091 to +0.160 | $+920.11 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2043 vs market 0.2110 -> **model is sharper**

## 3:30 left (3859 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3811 | 66.4% | 64.4% | +0.020 | +0.006 to +0.033 | $+750.02 | PASSES |
| Lean (bet the side BTC is on now) | 3817 | 72.8% | 71.7% | +0.011 | -0.003 to +0.025 | $+416.70 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2218 | 37.9% | 32.9% | +0.050 | +0.032 to +0.067 | $+1104.36 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 430 | 63.0% | 51.5% | +0.115 | +0.071 to +0.160 | $+496.64 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1830 vs market 0.1872 -> **model is sharper**

## 3:00 left (3883 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3816 | 67.0% | 63.7% | +0.033 | +0.020 to +0.046 | $+1259.48 | PASSES |
| Lean (bet the side BTC is on now) | 3820 | 76.0% | 75.4% | +0.007 | -0.006 to +0.020 | $+261.77 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2468 | 31.8% | 28.1% | +0.037 | +0.022 to +0.052 | $+910.95 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 151 | 87.4% | 72.4% | +0.150 | +0.096 to +0.204 | $+226.74 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1646 vs market 0.1670 -> **model is sharper**

## 2:00 left (3880 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3582 | 61.5% | 59.3% | +0.023 | +0.011 to +0.034 | $+806.48 | PASSES |
| Lean (bet the side BTC is on now) | 3514 | 82.3% | 80.2% | +0.020 | +0.008 to +0.032 | $+715.68 | PASSES |
| Edge (model beats the ask by 3c+) | 2921 | 20.5% | 19.1% | +0.014 | +0.003 to +0.026 | $+419.84 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 97 | 90.7% | 73.0% | +0.177 | +0.119 to +0.236 | $+172.02 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1271 vs market 0.1261 -> **market is sharper**

## 1:00 left (3822 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2815 | 49.2% | 45.8% | +0.034 | +0.023 to +0.045 | $+958.72 | PASSES |
| Lean (bet the side BTC is on now) | 2301 | 86.5% | 81.3% | +0.052 | +0.039 to +0.066 | $+1203.22 | PASSES |
| Edge (model beats the ask by 3c+) | 3373 | 14.7% | 11.7% | +0.030 | +0.021 to +0.039 | $+1010.84 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0810 vs market 0.0887 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4005, bias $-0.01, sd $0.26 (set BASIS_SD near 0)
- spot at open: n=4004, bias $-4.02, sd $36.21 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4717 | 2383 | 55% | 57% |
| 60%-70% | 4215 | 2550 | 65% | 71% |
| 70%-80% | 3421 | 2291 | 75% | 82% |
| 80%-90% | 6727 | 3005 | 87% | 97% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3988 | 18911 | 0.1544 | 0.1582 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4036 (3988 with decision logging, v16+)
- Markets with a signal: 1281
- Alerts attempted: 608 · delivered: 600 · delivery failed: 8
- Simulated fills (quote available, size not verified): 155
- Expired alerts: 445 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 505 markets, would have won 347, +477.62 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 234 markets, would have won 185, +622.66 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 23 markets, would have won 16, +16.83 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 555/600 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4130 · valid comparisons: 3811
- Missing/untrusted: 78 sampling gaps (>6s hole or <20 samples), 209 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.21, typical gap $8.10, worst $359.05
- Coinbase would have named the wrong winner: 94/3811 (2.5%)
- Rounds settling within $10 of the target: 392, wrong winner 88 (22%)
- Rounds settling within $25 of the target: 977, wrong winner 94 (10%)
- Rounds settling within $50 of the target: 1735, wrong winner 94 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 599 (goal: 300)
- Simulated paper trades: 155 · no-trade (expired/unconfirmed): 444
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 65/155 = 42% vs break-even 44.9% (price paid + fee)
- Paper P&L after fees: -179.11 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 608
- Coinbase trade -> we received it: median 975 ms (worst 11434)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1607 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 269/599 | 330 | 0 | +268.09 |
| 10s | 249/599 | 350 | 0 | +206.54 |
| 20s | 212/599 | 387 | 0 | +22.32 |
| 30s | 155/599 | 444 | 0 | -179.11 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 376 · loops: 620307 · loops over 5s: 33 (0.01%)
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

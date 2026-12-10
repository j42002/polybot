# polybot report

Updated 2026-12-10 02:03 UTC | 19494 checkpoints logged | 18784 graded | 3973 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3925 settled rounds observed · 593 alerts (585 delivered) · **153 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 94/3749 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 315
2. **Model vs market accuracy (Brier, lower is better):** model 0.1545 vs market 0.1584 on 3925 rounds -> model sharper
3. **Simulated profit after fees:** -179.06 on 153 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.03 to +0.69
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 153 trades at the live 0.11 coefficient -192.25 · zero fee -95.66. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 267/585 · 10s 247/585 · 20s 210/585 · 30s 153/585
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 370 runs, stalls over 5s 33/610407 loops, longest BTC price gap 21.8s · checks with no market quote 601/19222 (book fallback used 7376) · bad close samples 77 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 153/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 153/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 356/584 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 153 tickets at every delay (right 64/153): 5s -218.12 · 10s -225.91 · 20s -213.23 · 30s -179.06. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 114, of which right 80/114. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3587 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3550 | 66.2% | 65.5% | +0.007 | -0.008 to +0.022 | $+255.07 | NO EDGE |
| Lean (bet the side BTC is on now) | 3553 | 67.8% | 67.6% | +0.002 | -0.013 to +0.017 | $+68.38 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1809 | 44.7% | 38.1% | +0.066 | +0.045 to +0.086 | $+1191.32 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 717 | 62.9% | 50.6% | +0.123 | +0.088 to +0.158 | $+884.28 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2045 vs market 0.2114 -> **model is sharper**

## 3:30 left (3797 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3749 | 66.3% | 64.4% | +0.019 | +0.005 to +0.033 | $+719.04 | PASSES |
| Lean (bet the side BTC is on now) | 3755 | 72.8% | 71.7% | +0.011 | -0.003 to +0.025 | $+410.06 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2183 | 37.9% | 32.9% | +0.050 | +0.032 to +0.067 | $+1085.91 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 421 | 62.9% | 51.4% | +0.116 | +0.071 to +0.161 | $+488.16 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1831 vs market 0.1874 -> **model is sharper**

## 3:00 left (3821 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3754 | 67.0% | 63.8% | +0.032 | +0.019 to +0.045 | $+1195.39 | PASSES |
| Lean (bet the side BTC is on now) | 3758 | 75.9% | 75.4% | +0.006 | -0.007 to +0.019 | $+221.45 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2421 | 31.6% | 28.1% | +0.036 | +0.020 to +0.051 | $+862.88 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 150 | 87.3% | 72.4% | +0.149 | +0.095 to +0.203 | $+223.75 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1648 vs market 0.1670 -> **model is sharper**

## 2:00 left (3818 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3527 | 61.5% | 59.2% | +0.023 | +0.012 to +0.035 | $+825.96 | PASSES |
| Lean (bet the side BTC is on now) | 3459 | 82.3% | 80.3% | +0.020 | +0.008 to +0.032 | $+693.26 | PASSES |
| Edge (model beats the ask by 3c+) | 2871 | 20.6% | 19.1% | +0.015 | +0.003 to +0.027 | $+432.30 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 96 | 90.6% | 73.1% | +0.175 | +0.116 to +0.234 | $+168.44 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1271 vs market 0.1263 -> **market is sharper**

## 1:00 left (3761 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2764 | 49.2% | 45.8% | +0.034 | +0.023 to +0.046 | $+950.51 | PASSES |
| Lean (bet the side BTC is on now) | 2260 | 86.5% | 81.3% | +0.053 | +0.039 to +0.066 | $+1188.20 | PASSES |
| Edge (model beats the ask by 3c+) | 3319 | 14.6% | 11.6% | +0.030 | +0.021 to +0.039 | $+997.80 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0809 vs market 0.0887 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3942, bias $-0.01, sd $0.26 (set BASIS_SD near 0)
- spot at open: n=3941, bias $-4.09, sd $36.36 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4639 | 2340 | 55% | 57% |
| 60%-70% | 4148 | 2513 | 65% | 70% |
| 70%-80% | 3359 | 2253 | 75% | 82% |
| 80%-90% | 6627 | 2960 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3925 | 18604 | 0.1545 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3973 (3925 with decision logging, v16+)
- Markets with a signal: 1257
- Alerts attempted: 593 · delivered: 585 · delivery failed: 8
- Simulated fills (quote available, size not verified): 153
- Expired alerts: 432 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 500 markets, would have won 342, +455.13 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 231 markets, would have won 183, +618.64 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 21 markets, would have won 14, +11.04 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 542/585 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4064 · valid comparisons: 3749
- Missing/untrusted: 77 sampling gaps (>6s hole or <20 samples), 206 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.30, typical gap $8.13, worst $359.05
- Coinbase would have named the wrong winner: 94/3749 (2.5%)
- Rounds settling within $10 of the target: 383, wrong winner 88 (23%)
- Rounds settling within $25 of the target: 958, wrong winner 94 (10%)
- Rounds settling within $50 of the target: 1704, wrong winner 94 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 584 (goal: 300)
- Simulated paper trades: 153 · no-trade (expired/unconfirmed): 431
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 64/153 = 42% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -179.06 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 593
- Coinbase trade -> we received it: median 979 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1601 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 267/584 | 317 | 0 | +268.14 |
| 10s | 247/584 | 337 | 0 | +206.59 |
| 20s | 210/584 | 374 | 0 | +22.37 |
| 30s | 153/584 | 431 | 0 | -179.06 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 370 · loops: 610407 · loops over 5s: 33 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

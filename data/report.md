# polybot report

Updated 2026-12-10 09:38 UTC | 19913 checkpoints logged | 19191 graded | 4057 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4009 settled rounds observed · 610 alerts (602 delivered) · **155 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 95/3831 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 321
2. **Model vs market accuracy (Brier, lower is better):** model 0.1543 vs market 0.1580 on 4009 rounds -> model sharper
3. **Simulated profit after fees:** -179.11 on 155 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.00 to +0.69
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 155 trades at the live 0.11 coefficient -192.44 · zero fee -94.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 270/602 · 10s 250/602 · 20s 213/602 · 30s 155/602
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 378 runs, stalls over 5s 33/623607 loops, longest BTC price gap 21.8s · checks with no market quote 610/19641 (book fallback used 7530) · bad close samples 78 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 155/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 155/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 368/601 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 155 tickets at every delay (right 65/155): 5s -218.17 · 10s -225.96 · 20s -213.28 · 30s -179.11. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 115, of which right 81/115. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3667 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3630 | 66.2% | 65.5% | +0.008 | -0.007 to +0.023 | $+279.89 | NO EDGE |
| Lean (bet the side BTC is on now) | 3633 | 68.0% | 67.6% | +0.004 | -0.011 to +0.019 | $+132.83 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1848 | 45.0% | 38.2% | +0.068 | +0.047 to +0.088 | $+1250.91 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 735 | 63.4% | 50.6% | +0.128 | +0.093 to +0.162 | $+938.50 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2109 -> **model is sharper**

## 3:30 left (3879 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3831 | 66.4% | 64.4% | +0.020 | +0.007 to +0.034 | $+776.47 | PASSES |
| Lean (bet the side BTC is on now) | 3837 | 72.9% | 71.8% | +0.011 | -0.002 to +0.025 | $+431.27 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2229 | 37.9% | 32.9% | +0.050 | +0.032 to +0.067 | $+1105.88 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 430 | 63.0% | 51.5% | +0.115 | +0.071 to +0.160 | $+496.64 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1828 vs market 0.1870 -> **model is sharper**

## 3:00 left (3903 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3836 | 66.9% | 63.7% | +0.033 | +0.020 to +0.046 | $+1263.14 | PASSES |
| Lean (bet the side BTC is on now) | 3840 | 76.1% | 75.4% | +0.007 | -0.006 to +0.020 | $+279.38 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2483 | 31.7% | 28.0% | +0.037 | +0.021 to +0.052 | $+907.96 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 151 | 87.4% | 72.4% | +0.150 | +0.096 to +0.204 | $+226.74 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1644 vs market 0.1667 -> **model is sharper**

## 2:00 left (3900 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3602 | 61.4% | 59.3% | +0.022 | +0.010 to +0.033 | $+786.08 | PASSES |
| Lean (bet the side BTC is on now) | 3534 | 82.2% | 80.2% | +0.020 | +0.008 to +0.032 | $+699.82 | PASSES |
| Edge (model beats the ask by 3c+) | 2938 | 20.4% | 19.1% | +0.013 | +0.001 to +0.025 | $+377.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 97 | 90.7% | 73.0% | +0.177 | +0.119 to +0.236 | $+172.02 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1273 vs market 0.1260 -> **market is sharper**

## 1:00 left (3842 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2829 | 49.3% | 45.9% | +0.034 | +0.023 to +0.045 | $+969.41 | PASSES |
| Lean (bet the side BTC is on now) | 2313 | 86.5% | 81.2% | +0.053 | +0.039 to +0.066 | $+1217.76 | PASSES |
| Edge (model beats the ask by 3c+) | 3393 | 14.7% | 11.7% | +0.030 | +0.021 to +0.038 | $+1008.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0809 vs market 0.0886 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4026, bias $-0.01, sd $0.26 (set BASIS_SD near 0)
- spot at open: n=4025, bias $-4.01, sd $36.18 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4736 | 2395 | 55% | 57% |
| 60%-70% | 4242 | 2565 | 65% | 71% |
| 70%-80% | 3440 | 2303 | 75% | 82% |
| 80%-90% | 6762 | 3020 | 87% | 97% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4009 | 19011 | 0.1543 | 0.158 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4057 (4009 with decision logging, v16+)
- Markets with a signal: 1285
- Alerts attempted: 610 · delivered: 602 · delivery failed: 8
- Simulated fills (quote available, size not verified): 155
- Expired alerts: 447 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 506 markets, would have won 348, +481.10 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 235 markets, would have won 186, +628.74 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 23 markets, would have won 16, +16.83 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 556/602 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4152 · valid comparisons: 3831
- Missing/untrusted: 78 sampling gaps (>6s hole or <20 samples), 211 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.18, typical gap $8.09, worst $359.05
- Coinbase would have named the wrong winner: 95/3831 (2.5%)
- Rounds settling within $10 of the target: 395, wrong winner 89 (23%)
- Rounds settling within $25 of the target: 981, wrong winner 95 (10%)
- Rounds settling within $50 of the target: 1746, wrong winner 95 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 601 (goal: 300)
- Simulated paper trades: 155 · no-trade (expired/unconfirmed): 446
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 65/155 = 42% vs break-even 44.9% (price paid + fee)
- Paper P&L after fees: -179.11 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 610
- Coinbase trade -> we received it: median 975 ms (worst 11434)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1607 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 270/601 | 331 | 0 | +275.53 |
| 10s | 250/601 | 351 | 0 | +213.98 |
| 20s | 213/601 | 388 | 0 | +29.76 |
| 30s | 155/601 | 446 | 0 | -179.11 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 378 · loops: 623607 · loops over 5s: 33 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

# polybot report

Updated 2027-01-02 05:33 UTC | 49193 checkpoints logged | 43072 graded | 9985 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9937 settled rounds observed · 1285 alerts (1247 delivered) · **330 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 200/9495 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 976
2. **Model vs market accuracy (Brier, lower is better):** model 0.1534 vs market 0.1567 on 9937 rounds -> model sharper
3. **Simulated profit after fees:** -334.66 on 330 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.29 to +0.26
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 330 trades at the live 0.11 coefficient -362.72 · zero fee -157.19. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 657/1247 · 10s 574/1247 · 20s 437/1247 · 30s 330/1247
5. **Max drawdown:** -447.03
6. **Loop health and missing data:** 953 runs, stalls over 5s 100/1572156 loops, longest BTC price gap 1162.7s · checks with no market quote 6012/48921 (book fallback used 15331) · bad close samples 205 · undelivered alerts 38 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 330/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 330/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 758/1246 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 330 tickets at every delay (right 139/330): 5s -420.31 · 10s -430.15 · 20s -420.42 · 30s -334.66. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 327, of which right 219/327. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7591 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7543 | 65.9% | 65.3% | +0.007 | -0.004 to +0.017 | $+495.61 | NO EDGE |
| Lean (bet the side BTC is on now) | 7554 | 68.0% | 67.5% | +0.005 | -0.005 to +0.015 | $+372.52 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3717 | 45.0% | 38.6% | +0.064 | +0.049 to +0.078 | $+2363.87 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1483 | 63.7% | 50.7% | +0.130 | +0.106 to +0.154 | $+1924.36 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2092 -> **model is sharper**

## 3:30 left (8130 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8065 | 65.7% | 64.2% | +0.016 | +0.006 to +0.025 | $+1253.12 | PASSES |
| Lean (bet the side BTC is on now) | 8081 | 72.6% | 71.7% | +0.009 | -0.000 to +0.018 | $+724.99 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4572 | 38.2% | 33.4% | +0.048 | +0.036 to +0.060 | $+2191.47 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 923 | 62.6% | 50.9% | +0.118 | +0.087 to +0.148 | $+1084.58 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1886 -> **model is sharper**

## 3:00 left (8393 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8292 | 65.8% | 63.5% | +0.023 | +0.015 to +0.032 | $+1943.91 | PASSES |
| Lean (bet the side BTC is on now) | 8307 | 75.7% | 74.9% | +0.008 | -0.000 to +0.017 | $+705.01 | NO EDGE |
| Edge (model beats the ask by 3c+) | 5180 | 32.2% | 28.5% | +0.037 | +0.027 to +0.048 | $+1939.69 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 293 | 85.7% | 72.2% | +0.135 | +0.095 to +0.175 | $+395.24 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1663 vs market 0.1685 -> **model is sharper**

## 2:00 left (9456 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8872 | 61.7% | 59.2% | +0.024 | +0.017 to +0.032 | $+2152.32 | PASSES |
| Lean (bet the side BTC is on now) | 8747 | 81.5% | 79.5% | +0.020 | +0.012 to +0.027 | $+1709.65 | PASSES |
| Edge (model beats the ask by 3c+) | 7094 | 22.5% | 20.2% | +0.023 | +0.015 to +0.031 | $+1643.45 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 282 | 90.1% | 72.2% | +0.179 | +0.144 to +0.214 | $+504.50 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1311 vs market 0.1312 -> **model is sharper**

## 1:00 left (9502 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7200 | 50.4% | 47.3% | +0.031 | +0.024 to +0.038 | $+2249.97 | PASSES |
| Lean (bet the side BTC is on now) | 6043 | 86.3% | 81.3% | +0.050 | +0.042 to +0.059 | $+3036.84 | PASSES |
| Edge (model beats the ask by 3c+) | 8384 | 14.7% | 12.0% | +0.027 | +0.022 to +0.033 | $+2272.77 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0850 vs market 0.0902 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9951, bias $-0.00, sd $0.16 (set BASIS_SD near 0)
- spot at open: n=9949, bias $-1.52, sd $30.89 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 10478 | 5415 | 55% | 57% |
| 60%-70% | 9488 | 5832 | 65% | 71% |
| 70%-80% | 7674 | 5291 | 75% | 83% |
| 80%-90% | 15421 | 7278 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9937 | 42892 | 0.1534 | 0.1567 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9985 (9937 with decision logging, v16+)
- Markets with a signal: 2735
- Alerts attempted: 1285 · delivered: 1247 · delivery failed: 38
- Simulated fills (quote available, size not verified): 330
- Expired alerts: 917 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1092 markets, would have won 761, +1094.82 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 471 markets, would have won 376, +1260.00 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 10 markets, would have won 5, -3.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 61 markets, would have won 51, +119.29 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1189/1247 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 10471 · valid comparisons: 9495
- Missing/untrusted: 205 sampling gaps (>6s hole or <20 samples), 733 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.73, typical gap $14.01, worst $559.71
- Coinbase would have named the wrong winner: 200/9495 (2.1%)
- Rounds settling within $10 of the target: 1260, wrong winner 185 (15%)
- Rounds settling within $25 of the target: 3003, wrong winner 196 (7%)
- Rounds settling within $50 of the target: 5155, wrong winner 196 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1246 (goal: 300)
- Simulated paper trades: 330 · no-trade (expired/unconfirmed): 916
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 139/330 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -334.66 at $10 a trade · max drawdown: -447.03

## Ticket speed (measured, not assumed)

- Tickets: 1285
- Coinbase trade -> we received it: median 1012 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 67 ms (worst 614)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 657/1246 | 589 | 0 | +721.03 |
| 10s | 574/1246 | 672 | 0 | +513.81 |
| 20s | 437/1246 | 809 | 0 | +27.08 |
| 30s | 330/1246 | 916 | 0 | -334.66 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 953 · loops: 1572156 · loops over 5s: 100 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

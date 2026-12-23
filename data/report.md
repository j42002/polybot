# polybot report

Updated 2026-12-23 15:23 UTC | 36821 checkpoints logged | 33584 graded | 7482 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7434 settled rounds observed · 989 alerts (970 delivered) · **253 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 149/7098 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 725
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1573 on 7434 rounds -> model sharper
3. **Simulated profit after fees:** -289.88 on 253 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.61 to +0.32
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 253 trades at the live 0.11 coefficient -311.58 · zero fee -152.64. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 485/970 · 10s 422/970 · 20s 350/970 · 30s 253/970
5. **Max drawdown:** -374.55
6. **Loop health and missing data:** 712 runs, stalls over 5s 67/1174611 loops, longest BTC price gap 1162.7s · checks with no market quote 3128/36549 (book fallback used 12501) · bad close samples 163 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 253/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 253/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 595/969 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 253 tickets at every delay (right 105/253): 5s -389.93 · 10s -396.33 · 20s -377.83 · 30s -289.88. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 232, of which right 158/232. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6135 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6089 | 66.0% | 65.4% | +0.006 | -0.006 to +0.017 | $+336.08 | NO EDGE |
| Lean (bet the side BTC is on now) | 6098 | 67.9% | 67.6% | +0.003 | -0.008 to +0.015 | $+197.36 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3010 | 45.1% | 38.4% | +0.067 | +0.051 to +0.083 | $+2023.30 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1187 | 63.8% | 50.7% | +0.131 | +0.104 to +0.157 | $+1549.83 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2098 -> **model is sharper**

## 3:30 left (6508 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6447 | 65.9% | 64.3% | +0.016 | +0.005 to +0.026 | $+1002.15 | PASSES |
| Lean (bet the side BTC is on now) | 6460 | 72.6% | 71.8% | +0.007 | -0.003 to +0.018 | $+475.07 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3680 | 37.8% | 33.0% | +0.048 | +0.035 to +0.062 | $+1781.59 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 711 | 63.0% | 50.9% | +0.121 | +0.086 to +0.155 | $+858.11 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1885 -> **model is sharper**

## 3:00 left (6657 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6566 | 66.2% | 63.6% | +0.026 | +0.016 to +0.036 | $+1727.76 | PASSES |
| Lean (bet the side BTC is on now) | 6582 | 75.8% | 75.1% | +0.007 | -0.003 to +0.017 | $+440.93 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4137 | 32.1% | 28.3% | +0.038 | +0.026 to +0.050 | $+1586.10 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 242 | 85.1% | 72.3% | +0.129 | +0.083 to +0.174 | $+311.38 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1657 vs market 0.1680 -> **model is sharper**

## 2:00 left (7179 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6725 | 62.0% | 59.5% | +0.026 | +0.017 to +0.034 | $+1727.36 | PASSES |
| Lean (bet the side BTC is on now) | 6633 | 82.3% | 79.9% | +0.023 | +0.015 to +0.032 | $+1549.29 | PASSES |
| Edge (model beats the ask by 3c+) | 5359 | 22.0% | 19.9% | +0.020 | +0.012 to +0.029 | $+1094.71 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 206 | 91.3% | 72.5% | +0.188 | +0.148 to +0.227 | $+386.62 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1288 vs market 0.1293 -> **model is sharper**

## 1:00 left (7105 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5347 | 49.8% | 46.7% | +0.031 | +0.023 to +0.039 | $+1655.36 | PASSES |
| Lean (bet the side BTC is on now) | 4470 | 86.7% | 81.6% | +0.051 | +0.042 to +0.061 | $+2297.53 | PASSES |
| Edge (model beats the ask by 3c+) | 6241 | 14.9% | 12.0% | +0.029 | +0.023 to +0.036 | $+1834.26 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0828 vs market 0.0892 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7448, bias $-0.00, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7446, bias $-1.47, sd $34.19 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8174 | 4189 | 55% | 57% |
| 60%-70% | 7460 | 4568 | 65% | 71% |
| 70%-80% | 5965 | 4081 | 75% | 83% |
| 80%-90% | 11974 | 5529 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7434 | 33404 | 0.1535 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7482 (7434 with decision logging, v16+)
- Markets with a signal: 2148
- Alerts attempted: 989 · delivered: 970 · delivery failed: 19
- Simulated fills (quote available, size not verified): 253
- Expired alerts: 717 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 871 markets, would have won 601, +829.34 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 384 markets, would have won 309, +1052.89 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 6 markets, would have won 2, -11.45 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 46 markets, would have won 36, +68.23 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 918/970 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7823 · valid comparisons: 7098
- Missing/untrusted: 163 sampling gaps (>6s hole or <20 samples), 524 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.78, typical gap $16.03, worst $559.71
- Coinbase would have named the wrong winner: 149/7098 (2.1%)
- Rounds settling within $10 of the target: 846, wrong winner 138 (16%)
- Rounds settling within $25 of the target: 2081, wrong winner 145 (7%)
- Rounds settling within $50 of the target: 3635, wrong winner 145 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 969 (goal: 300)
- Simulated paper trades: 253 · no-trade (expired/unconfirmed): 716
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 105/253 = 42% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -289.88 at $10 a trade · max drawdown: -374.55

## Ticket speed (measured, not assumed)

- Tickets: 989
- Coinbase trade -> we received it: median 1001 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 485/969 | 484 | 0 | +510.85 |
| 10s | 422/969 | 547 | 0 | +364.34 |
| 20s | 350/969 | 619 | 0 | +39.98 |
| 30s | 253/969 | 716 | 0 | -289.88 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 712 · loops: 1174611 · loops over 5s: 67 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

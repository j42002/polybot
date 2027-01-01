# polybot report

Updated 2027-01-01 13:22 UTC | 48304 checkpoints logged | 42384 graded | 9806 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9758 settled rounds observed · 1268 alerts (1231 delivered) · **325 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 196/9322 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 962
2. **Model vs market accuracy (Brier, lower is better):** model 0.1532 vs market 0.1566 on 9758 rounds -> model sharper
3. **Simulated profit after fees:** -351.04 on 325 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.37 to +0.21
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 325 trades at the live 0.11 coefficient -378.66 · zero fee -176.33. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 647/1231 · 10s 567/1231 · 20s 432/1231 · 30s 325/1231
5. **Max drawdown:** -447.03
6. **Loop health and missing data:** 936 runs, stalls over 5s 99/1544110 loops, longest BTC price gap 1162.7s · checks with no market quote 5806/48032 (book fallback used 15126) · bad close samples 202 · undelivered alerts 37 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 325/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 325/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 749/1230 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 325 tickets at every delay (right 136/325): 5s -441.62 · 10s -451.46 · 20s -438.23 · 30s -351.04. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 322, of which right 216/322. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7483 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7435 | 65.9% | 65.3% | +0.006 | -0.004 to +0.017 | $+457.94 | NO EDGE |
| Lean (bet the side BTC is on now) | 7446 | 67.9% | 67.5% | +0.004 | -0.006 to +0.014 | $+305.30 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3668 | 45.1% | 38.6% | +0.064 | +0.050 to +0.079 | $+2364.62 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1467 | 63.9% | 50.7% | +0.131 | +0.107 to +0.155 | $+1925.30 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2096 -> **model is sharper**

## 3:30 left (8012 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7947 | 65.7% | 64.1% | +0.016 | +0.006 to +0.025 | $+1270.15 | PASSES |
| Lean (bet the side BTC is on now) | 7963 | 72.5% | 71.6% | +0.009 | -0.001 to +0.018 | $+687.13 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4503 | 38.2% | 33.4% | +0.048 | +0.036 to +0.060 | $+2160.21 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 914 | 62.5% | 50.9% | +0.115 | +0.085 to +0.146 | $+1054.63 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1886 -> **model is sharper**

## 3:00 left (8269 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8168 | 65.9% | 63.5% | +0.024 | +0.015 to +0.033 | $+1970.37 | PASSES |
| Lean (bet the side BTC is on now) | 8183 | 75.7% | 74.9% | +0.008 | -0.001 to +0.017 | $+679.85 | NO EDGE |
| Edge (model beats the ask by 3c+) | 5101 | 32.3% | 28.5% | +0.038 | +0.027 to +0.048 | $+1916.77 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 293 | 85.7% | 72.2% | +0.135 | +0.095 to +0.175 | $+395.24 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1662 vs market 0.1684 -> **model is sharper**

## 2:00 left (9291 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8717 | 61.7% | 59.2% | +0.025 | +0.017 to +0.032 | $+2153.80 | PASSES |
| Lean (bet the side BTC is on now) | 8593 | 81.6% | 79.6% | +0.020 | +0.013 to +0.028 | $+1758.68 | PASSES |
| Edge (model beats the ask by 3c+) | 6946 | 22.5% | 20.2% | +0.023 | +0.016 to +0.031 | $+1624.74 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 277 | 90.3% | 72.2% | +0.181 | +0.145 to +0.216 | $+500.69 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1306 vs market 0.1308 -> **model is sharper**

## 1:00 left (9329 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7059 | 50.4% | 47.3% | +0.031 | +0.024 to +0.038 | $+2182.26 | PASSES |
| Lean (bet the side BTC is on now) | 5924 | 86.5% | 81.4% | +0.051 | +0.043 to +0.060 | $+3027.17 | PASSES |
| Edge (model beats the ask by 3c+) | 8226 | 14.7% | 12.0% | +0.027 | +0.021 to +0.033 | $+2219.74 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0844 vs market 0.0897 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9772, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9770, bias $-1.45, sd $30.95 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 10302 | 5323 | 55% | 57% |
| 60%-70% | 9336 | 5741 | 65% | 71% |
| 70%-80% | 7538 | 5199 | 75% | 83% |
| 80%-90% | 15197 | 7156 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9758 | 42204 | 0.1532 | 0.1566 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9806 (9758 with decision logging, v16+)
- Markets with a signal: 2706
- Alerts attempted: 1268 · delivered: 1231 · delivery failed: 37
- Simulated fills (quote available, size not verified): 325
- Expired alerts: 906 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1085 markets, would have won 755, +1078.87 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 466 markets, would have won 374, +1264.61 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 10 markets, would have won 5, -3.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1173/1231 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 10284 · valid comparisons: 9322
- Missing/untrusted: 202 sampling gaps (>6s hole or <20 samples), 722 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.72, typical gap $14.13, worst $559.71
- Coinbase would have named the wrong winner: 196/9322 (2.1%)
- Rounds settling within $10 of the target: 1232, wrong winner 181 (15%)
- Rounds settling within $25 of the target: 2935, wrong winner 192 (7%)
- Rounds settling within $50 of the target: 5043, wrong winner 192 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1230 (goal: 300)
- Simulated paper trades: 325 · no-trade (expired/unconfirmed): 905
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 136/325 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -351.04 at $10 a trade · max drawdown: -447.03

## Ticket speed (measured, not assumed)

- Tickets: 1268
- Coinbase trade -> we received it: median 1008 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 67 ms (worst 614)
- Decision -> Discord accepted: median 1613 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 647/1230 | 583 | 0 | +693.94 |
| 10s | 567/1230 | 663 | 0 | +513.62 |
| 20s | 432/1230 | 798 | 0 | +9.27 |
| 30s | 325/1230 | 905 | 0 | -351.04 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 936 · loops: 1544110 · loops over 5s: 99 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

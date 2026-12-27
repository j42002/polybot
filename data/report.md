# polybot report

Updated 2026-12-27 09:49 UTC | 41671 checkpoints logged | 37654 graded | 8468 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8420 settled rounds observed · 1129 alerts (1101 delivered) · **283 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 167/8039 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 828
2. **Model vs market accuracy (Brier, lower is better):** model 0.1541 vs market 0.1577 on 8420 rounds -> model sharper
3. **Simulated profit after fees:** -300.76 on 283 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.45 to +0.33
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 283 trades at the live 0.11 coefficient -324.80 · zero fee -148.76. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 556/1101 · 10s 486/1101 · 20s 385/1101 · 30s 283/1101
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 807 runs, stalls over 5s 84/1331312 loops, longest BTC price gap 1162.7s · checks with no market quote 3907/41399 (book fallback used 14043) · bad close samples 180 · undelivered alerts 28 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 283/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 283/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 676/1100 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 283 tickets at every delay (right 118/283): 5s -399.48 · 10s -405.86 · 20s -388.53 · 30s -300.76. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 273, of which right 186/273. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6825 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6778 | 66.0% | 65.3% | +0.006 | -0.004 to +0.017 | $+440.31 | NO EDGE |
| Lean (bet the side BTC is on now) | 6788 | 67.8% | 67.6% | +0.003 | -0.008 to +0.014 | $+186.24 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3351 | 45.1% | 38.6% | +0.065 | +0.050 to +0.080 | $+2189.96 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1328 | 63.9% | 50.8% | +0.132 | +0.106 to +0.157 | $+1749.41 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2043 vs market 0.2103 -> **model is sharper**

## 3:30 left (7257 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7194 | 65.9% | 64.2% | +0.017 | +0.007 to +0.027 | $+1247.07 | PASSES |
| Lean (bet the side BTC is on now) | 7209 | 72.5% | 71.7% | +0.008 | -0.002 to +0.018 | $+571.33 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4091 | 38.2% | 33.3% | +0.049 | +0.036 to +0.062 | $+1986.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 819 | 62.6% | 50.8% | +0.118 | +0.086 to +0.150 | $+968.01 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1845 vs market 0.1888 -> **model is sharper**

## 3:00 left (7445 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7352 | 66.0% | 63.4% | +0.026 | +0.017 to +0.035 | $+1904.08 | PASSES |
| Lean (bet the side BTC is on now) | 7368 | 75.6% | 74.9% | +0.007 | -0.002 to +0.016 | $+514.06 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4583 | 32.2% | 28.5% | +0.038 | +0.026 to +0.049 | $+1721.04 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 267 | 85.4% | 72.1% | +0.133 | +0.091 to +0.176 | $+355.44 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1666 vs market 0.1688 -> **model is sharper**

## 2:00 left (8083 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7595 | 62.0% | 59.5% | +0.025 | +0.017 to +0.033 | $+1885.07 | PASSES |
| Lean (bet the side BTC is on now) | 7490 | 81.7% | 79.7% | +0.020 | +0.012 to +0.029 | $+1534.80 | PASSES |
| Edge (model beats the ask by 3c+) | 6014 | 22.3% | 20.1% | +0.022 | +0.014 to +0.031 | $+1334.42 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 236 | 89.8% | 72.3% | +0.175 | +0.136 to +0.214 | $+413.10 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1307 vs market 0.1310 -> **model is sharper**

## 1:00 left (8044 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6097 | 50.4% | 47.3% | +0.031 | +0.023 to +0.038 | $+1870.85 | PASSES |
| Lean (bet the side BTC is on now) | 5112 | 86.8% | 81.7% | +0.051 | +0.042 to +0.060 | $+2599.87 | PASSES |
| Edge (model beats the ask by 3c+) | 7077 | 14.7% | 11.9% | +0.027 | +0.021 to +0.033 | $+1934.96 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0834 vs market 0.0891 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8434, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=8432, bias $-1.40, sd $32.66 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9242 | 4733 | 55% | 57% |
| 60%-70% | 8374 | 5127 | 65% | 71% |
| 70%-80% | 6669 | 4579 | 75% | 83% |
| 80%-90% | 13358 | 6210 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8420 | 37474 | 0.1541 | 0.1577 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8468 (8420 with decision logging, v16+)
- Markets with a signal: 2426
- Alerts attempted: 1129 · delivered: 1101 · delivery failed: 28
- Simulated fills (quote available, size not verified): 283
- Expired alerts: 818 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 971 markets, would have won 669, +924.19 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 429 markets, would have won 343, +1152.95 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 54 markets, would have won 44, +95.41 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1046/1101 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8867 · valid comparisons: 8039
- Missing/untrusted: 180 sampling gaps (>6s hole or <20 samples), 610 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.69, typical gap $15.10, worst $559.71
- Coinbase would have named the wrong winner: 167/8039 (2.1%)
- Rounds settling within $10 of the target: 1008, wrong winner 156 (15%)
- Rounds settling within $25 of the target: 2449, wrong winner 163 (7%)
- Rounds settling within $50 of the target: 4231, wrong winner 163 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1100 (goal: 300)
- Simulated paper trades: 283 · no-trade (expired/unconfirmed): 817
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 118/283 = 42% vs break-even 45.7% (price paid + fee)
- Paper P&L after fees: -300.76 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1129
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1615 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 556/1100 | 544 | 0 | +651.59 |
| 10s | 486/1100 | 614 | 0 | +462.36 |
| 20s | 385/1100 | 715 | 0 | +5.50 |
| 30s | 283/1100 | 817 | 0 | -300.76 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 807 · loops: 1331312 · loops over 5s: 84 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

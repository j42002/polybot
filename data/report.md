# polybot report

Updated 2026-12-12 09:04 UTC | 22412 checkpoints logged | 21258 graded | 4555 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4507 settled rounds observed · 669 alerts (659 delivered) · **171 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 103/4309 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 393
2. **Model vs market accuracy (Brier, lower is better):** model 0.1540 vs market 0.1582 on 4507 rounds -> model sharper
3. **Simulated profit after fees:** -140.02 on 171 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.58 to +0.94
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 171 trades at the live 0.11 coefficient -154.73 · zero fee -47.03. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 297/659 · 10s 275/659 · 20s 235/659 · 30s 172/659
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 428 runs, stalls over 5s 40/706090 loops, longest BTC price gap 21.8s · checks with no market quote 1042/22140 (book fallback used 8240) · bad close samples 90 · undelivered alerts 10 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 171/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 171/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 402/657 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 171 tickets at every delay (right 74/171): 5s -179.91 · 10s -185.57 · 20s -176.91 · 30s -140.02. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 125, of which right 87/125. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4013 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3973 | 65.8% | 65.5% | +0.002 | -0.012 to +0.017 | $+98.59 | NO EDGE |
| Lean (bet the side BTC is on now) | 3976 | 67.8% | 67.7% | +0.000 | -0.014 to +0.014 | $+2.74 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2018 | 45.0% | 38.0% | +0.070 | +0.050 to +0.089 | $+1410.64 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 791 | 63.3% | 50.5% | +0.128 | +0.095 to +0.161 | $+1012.06 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2048 vs market 0.2116 -> **model is sharper**

## 3:30 left (4262 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4210 | 66.3% | 64.4% | +0.020 | +0.007 to +0.033 | $+834.69 | PASSES |
| Lean (bet the side BTC is on now) | 4216 | 72.6% | 71.8% | +0.008 | -0.005 to +0.021 | $+351.77 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2437 | 37.8% | 32.8% | +0.051 | +0.034 to +0.067 | $+1236.11 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 476 | 62.8% | 51.4% | +0.114 | +0.072 to +0.156 | $+542.81 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1838 vs market 0.1882 -> **model is sharper**

## 3:00 left (4312 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4238 | 66.7% | 63.4% | +0.033 | +0.021 to +0.045 | $+1392.70 | PASSES |
| Lean (bet the side BTC is on now) | 4243 | 75.9% | 75.3% | +0.006 | -0.006 to +0.018 | $+255.02 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2723 | 32.2% | 28.0% | +0.042 | +0.027 to +0.056 | $+1132.26 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 159 | 86.2% | 72.3% | +0.139 | +0.084 to +0.193 | $+220.46 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1651 vs market 0.1681 -> **model is sharper**

## 2:00 left (4356 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4035 | 61.8% | 59.5% | +0.024 | +0.013 to +0.035 | $+955.38 | PASSES |
| Lean (bet the side BTC is on now) | 3963 | 82.7% | 80.3% | +0.024 | +0.013 to +0.036 | $+966.43 | PASSES |
| Edge (model beats the ask by 3c+) | 3259 | 21.0% | 19.2% | +0.018 | +0.006 to +0.029 | $+570.44 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 108 | 90.7% | 73.2% | +0.176 | +0.121 to +0.231 | $+189.97 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1265 vs market 0.1264 -> **market is sharper**

## 1:00 left (4315 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3182 | 49.4% | 46.0% | +0.033 | +0.023 to +0.044 | $+1059.85 | PASSES |
| Lean (bet the side BTC is on now) | 2610 | 87.1% | 81.5% | +0.056 | +0.044 to +0.069 | $+1472.38 | PASSES |
| Edge (model beats the ask by 3c+) | 3805 | 14.5% | 11.7% | +0.029 | +0.021 to +0.037 | $+1086.24 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0799 vs market 0.0876 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4521, bias $-0.01, sd $0.24 (set BASIS_SD near 0)
- spot at open: n=4520, bias $-3.58, sd $34.84 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5197 | 2651 | 55% | 57% |
| 60%-70% | 4713 | 2852 | 65% | 71% |
| 70%-80% | 3811 | 2561 | 75% | 83% |
| 80%-90% | 7526 | 3408 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4507 | 21078 | 0.154 | 0.1582 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4555 (4507 with decision logging, v16+)
- Markets with a signal: 1397
- Alerts attempted: 669 · delivered: 659 · delivery failed: 10
- Simulated fills (quote available, size not verified): 172
- Expired alerts: 487 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 549 markets, would have won 374, +497.21 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 249 markets, would have won 199, +685.94 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 2 markets, would have won 1, -1.25 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 26 markets, would have won 19, +31.83 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 612/659 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4702 · valid comparisons: 4309
- Missing/untrusted: 90 sampling gaps (>6s hole or <20 samples), 265 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.61, typical gap $7.85, worst $359.05
- Coinbase would have named the wrong winner: 103/4309 (2.4%)
- Rounds settling within $10 of the target: 450, wrong winner 97 (22%)
- Rounds settling within $25 of the target: 1118, wrong winner 103 (9%)
- Rounds settling within $50 of the target: 2000, wrong winner 103 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 657 (goal: 300)
- Simulated paper trades: 171 · no-trade (expired/unconfirmed): 486
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 74/171 = 43% vs break-even 44.9% (price paid + fee)
- Paper P&L after fees: -140.02 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 669
- Coinbase trade -> we received it: median 988 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 296/657 | 361 | 0 | +329.55 |
| 10s | 274/657 | 383 | 0 | +290.88 |
| 20s | 234/657 | 423 | 0 | +89.93 |
| 30s | 171/657 | 486 | 0 | -140.02 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 428 · loops: 706090 · loops over 5s: 40 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

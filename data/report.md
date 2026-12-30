# polybot report

Updated 2026-12-30 18:29 UTC | 46006 checkpoints logged | 40648 graded | 9342 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9294 settled rounds observed · 1211 alerts (1177 delivered) · **306 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 180/8876 valid rounds (2.0%) where Coinbase points at the wrong winner · missing 913
2. **Model vs market accuracy (Brier, lower is better):** model 0.1534 vs market 0.1573 on 9294 rounds -> model sharper
3. **Simulated profit after fees:** -331.07 on 306 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.41 to +0.25
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 306 trades at the live 0.11 coefficient -357.09 · zero fee -166.49. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 608/1177 · 10s 533/1177 · 20s 412/1177 · 30s 306/1177
5. **Max drawdown:** -393.37
6. **Loop health and missing data:** 891 runs, stalls over 5s 95/1469875 loops, longest BTC price gap 1162.7s · checks with no market quote 5245/45734 (book fallback used 14711) · bad close samples 195 · undelivered alerts 34 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 306/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 306/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 721/1176 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 306 tickets at every delay (right 128/306): 5s -418.52 · 10s -427.00 · 20s -414.73 · 30s -331.07. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 302, of which right 206/302. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7221 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7173 | 65.9% | 65.3% | +0.006 | -0.004 to +0.017 | $+457.14 | NO EDGE |
| Lean (bet the side BTC is on now) | 7184 | 67.9% | 67.6% | +0.003 | -0.007 to +0.014 | $+250.76 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3532 | 45.1% | 38.6% | +0.065 | +0.051 to +0.080 | $+2311.84 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1398 | 64.1% | 50.7% | +0.134 | +0.109 to +0.158 | $+1868.41 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2101 -> **model is sharper**

## 3:30 left (7721 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7658 | 65.9% | 64.2% | +0.016 | +0.007 to +0.026 | $+1241.47 | PASSES |
| Lean (bet the side BTC is on now) | 7673 | 72.4% | 71.7% | +0.008 | -0.002 to +0.017 | $+576.42 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4334 | 38.4% | 33.5% | +0.049 | +0.037 to +0.062 | $+2131.46 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 883 | 62.5% | 50.9% | +0.116 | +0.085 to +0.147 | $+1021.60 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1888 -> **model is sharper**

## 3:00 left (7956 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7859 | 66.0% | 63.5% | +0.026 | +0.017 to +0.035 | $+2013.63 | PASSES |
| Lean (bet the side BTC is on now) | 7873 | 75.7% | 74.9% | +0.008 | -0.001 to +0.017 | $+645.76 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4889 | 32.4% | 28.5% | +0.039 | +0.028 to +0.050 | $+1906.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 281 | 85.8% | 72.2% | +0.136 | +0.095 to +0.176 | $+380.83 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1685 -> **model is sharper**

## 2:00 left (8865 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8327 | 61.6% | 59.3% | +0.023 | +0.016 to +0.031 | $+1948.28 | PASSES |
| Lean (bet the side BTC is on now) | 8206 | 81.7% | 79.6% | +0.020 | +0.012 to +0.028 | $+1673.46 | PASSES |
| Edge (model beats the ask by 3c+) | 6610 | 22.6% | 20.1% | +0.025 | +0.016 to +0.033 | $+1623.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 262 | 90.5% | 72.1% | +0.184 | +0.148 to +0.220 | $+481.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1306 vs market 0.1313 -> **model is sharper**

## 1:00 left (8885 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6729 | 50.3% | 47.2% | +0.032 | +0.024 to +0.039 | $+2136.43 | PASSES |
| Lean (bet the side BTC is on now) | 5642 | 86.5% | 81.5% | +0.051 | +0.042 to +0.059 | $+2850.05 | PASSES |
| Edge (model beats the ask by 3c+) | 7830 | 14.8% | 11.9% | +0.028 | +0.023 to +0.034 | $+2214.80 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0843 vs market 0.0907 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9308, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9306, bias $-1.34, sd $31.47 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9901 | 5109 | 55% | 57% |
| 60%-70% | 8985 | 5526 | 65% | 71% |
| 70%-80% | 7205 | 4970 | 75% | 83% |
| 80%-90% | 14546 | 6824 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9294 | 40468 | 0.1534 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9342 (9294 with decision logging, v16+)
- Markets with a signal: 2587
- Alerts attempted: 1211 · delivered: 1177 · delivery failed: 34
- Simulated fills (quote available, size not verified): 306
- Expired alerts: 871 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1037 markets, would have won 720, +1027.25 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 447 markets, would have won 359, +1210.10 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1119/1177 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9789 · valid comparisons: 8876
- Missing/untrusted: 195 sampling gaps (>6s hole or <20 samples), 680 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.62, typical gap $14.40, worst $559.71
- Coinbase would have named the wrong winner: 180/8876 (2.0%)
- Rounds settling within $10 of the target: 1157, wrong winner 169 (15%)
- Rounds settling within $25 of the target: 2760, wrong winner 176 (6%)
- Rounds settling within $50 of the target: 4750, wrong winner 176 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1176 (goal: 300)
- Simulated paper trades: 306 · no-trade (expired/unconfirmed): 870
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 128/306 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -331.07 at $10 a trade · max drawdown: -393.37

## Ticket speed (measured, not assumed)

- Tickets: 1211
- Coinbase trade -> we received it: median 1006 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 236s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 608/1176 | 568 | 0 | +725.25 |
| 10s | 533/1176 | 643 | 0 | +518.91 |
| 20s | 412/1176 | 764 | 0 | +22.43 |
| 30s | 306/1176 | 870 | 0 | -331.07 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 891 · loops: 1469875 · loops over 5s: 95 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

# polybot report

Updated 2026-12-31 15:28 UTC | 47151 checkpoints logged | 41568 graded | 9572 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9524 settled rounds observed · 1234 alerts (1199 delivered) · **309 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 184/9098 valid rounds (2.0%) where Coinbase points at the wrong winner · missing 933
2. **Model vs market accuracy (Brier, lower is better):** model 0.1532 vs market 0.1571 on 9524 rounds -> model sharper
3. **Simulated profit after fees:** -335.59 on 309 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.41 to +0.24
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 309 trades at the live 0.11 coefficient -361.86 · zero fee -169.46. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 619/1199 · 10s 541/1199 · 20s 415/1199 · 30s 309/1199
5. **Max drawdown:** -393.37
6. **Loop health and missing data:** 913 runs, stalls over 5s 97/1506169 loops, longest BTC price gap 1162.7s · checks with no market quote 5472/46879 (book fallback used 14971) · bad close samples 198 · undelivered alerts 35 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 309/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 309/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 730/1198 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 309 tickets at every delay (right 129/309): 5s -427.28 · 10s -435.72 · 20s -423.48 · 30s -335.59. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 310, of which right 208/310. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7369 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7321 | 66.0% | 65.3% | +0.007 | -0.003 to +0.017 | $+510.79 | NO EDGE |
| Lean (bet the side BTC is on now) | 7332 | 68.0% | 67.6% | +0.004 | -0.006 to +0.015 | $+329.63 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3602 | 45.1% | 38.6% | +0.065 | +0.051 to +0.080 | $+2348.81 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1429 | 64.2% | 50.7% | +0.134 | +0.110 to +0.159 | $+1921.72 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2096 -> **model is sharper**

## 3:30 left (7883 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7819 | 65.7% | 64.2% | +0.015 | +0.005 to +0.024 | $+1165.39 | PASSES |
| Lean (bet the side BTC is on now) | 7834 | 72.4% | 71.7% | +0.007 | -0.002 to +0.017 | $+583.70 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4425 | 38.2% | 33.4% | +0.048 | +0.035 to +0.060 | $+2116.06 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 899 | 62.2% | 51.0% | +0.112 | +0.081 to +0.143 | $+1007.53 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1885 -> **model is sharper**

## 3:00 left (8128 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8028 | 65.9% | 63.5% | +0.024 | +0.015 to +0.033 | $+1905.12 | PASSES |
| Lean (bet the side BTC is on now) | 8042 | 75.7% | 74.9% | +0.008 | -0.001 to +0.017 | $+631.10 | NO EDGE |
| Edge (model beats the ask by 3c+) | 5001 | 32.4% | 28.5% | +0.039 | +0.028 to +0.050 | $+1952.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 289 | 85.8% | 72.2% | +0.136 | +0.096 to +0.176 | $+393.74 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1686 -> **model is sharper**

## 2:00 left (9081 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8518 | 61.6% | 59.2% | +0.024 | +0.017 to +0.032 | $+2076.85 | PASSES |
| Lean (bet the side BTC is on now) | 8394 | 81.7% | 79.6% | +0.020 | +0.012 to +0.028 | $+1693.52 | PASSES |
| Edge (model beats the ask by 3c+) | 6775 | 22.6% | 20.1% | +0.025 | +0.017 to +0.033 | $+1684.26 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 268 | 90.7% | 72.1% | +0.186 | +0.151 to +0.221 | $+498.33 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1305 vs market 0.1312 -> **model is sharper**

## 1:00 left (9107 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6887 | 50.4% | 47.2% | +0.032 | +0.025 to +0.039 | $+2211.07 | PASSES |
| Lean (bet the side BTC is on now) | 5776 | 86.5% | 81.4% | +0.051 | +0.043 to +0.060 | $+2970.30 | PASSES |
| Edge (model beats the ask by 3c+) | 8022 | 14.8% | 11.9% | +0.028 | +0.023 to +0.034 | $+2269.84 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0841 vs market 0.0905 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9538, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9536, bias $-1.34, sd $31.23 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 10113 | 5223 | 55% | 57% |
| 60%-70% | 9154 | 5631 | 65% | 71% |
| 70%-80% | 7377 | 5091 | 75% | 83% |
| 80%-90% | 14913 | 6997 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9524 | 41388 | 0.1532 | 0.1571 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9572 (9524 with decision logging, v16+)
- Markets with a signal: 2644
- Alerts attempted: 1234 · delivered: 1199 · delivery failed: 35
- Simulated fills (quote available, size not verified): 309
- Expired alerts: 890 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1067 markets, would have won 743, +1076.05 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 454 markets, would have won 366, +1243.48 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1141/1199 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 10031 · valid comparisons: 9098
- Missing/untrusted: 198 sampling gaps (>6s hole or <20 samples), 697 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.58, typical gap $14.24, worst $559.71
- Coinbase would have named the wrong winner: 184/9098 (2.0%)
- Rounds settling within $10 of the target: 1185, wrong winner 173 (15%)
- Rounds settling within $25 of the target: 2821, wrong winner 180 (6%)
- Rounds settling within $50 of the target: 4866, wrong winner 180 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1198 (goal: 300)
- Simulated paper trades: 309 · no-trade (expired/unconfirmed): 889
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 129/309 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -335.59 at $10 a trade · max drawdown: -393.37

## Ticket speed (measured, not assumed)

- Tickets: 1234
- Coinbase trade -> we received it: median 1005 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 614)
- Decision -> Discord accepted: median 1615 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 619/1198 | 579 | 0 | +668.11 |
| 10s | 541/1198 | 657 | 0 | +493.28 |
| 20s | 415/1198 | 783 | 0 | +13.68 |
| 30s | 309/1198 | 889 | 0 | -335.59 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 913 · loops: 1506169 · loops over 5s: 97 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

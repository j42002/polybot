# polybot report

Updated 2026-12-20 03:08 UTC | 32276 checkpoints logged | 29845 graded | 6561 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6513 settled rounds observed · 865 alerts (849 delivered) · **225 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 139/6219 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 636
2. **Model vs market accuracy (Brier, lower is better):** model 0.1538 vs market 0.1574 on 6513 rounds -> model sharper
3. **Simulated profit after fees:** -192.85 on 225 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.42 to +0.71
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 225 trades at the live 0.11 coefficient -212.26 · zero fee -69.94. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 424/849 · 10s 381/849 · 20s 320/849 · 30s 225/849
5. **Max drawdown:** -263.51
6. **Loop health and missing data:** 624 runs, stalls over 5s 61/1029434 loops, longest BTC price gap 1162.7s · checks with no market quote 2319/32004 (book fallback used 11196) · bad close samples 145 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 225/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 225/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 521/848 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 225 tickets at every delay (right 96/225): 5s -279.30 · 10s -284.88 · 20s -278.49 · 30s -192.85. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 199, of which right 138/199. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5528 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5483 | 65.9% | 65.6% | +0.003 | -0.009 to +0.015 | $+173.25 | NO EDGE |
| Lean (bet the side BTC is on now) | 5491 | 68.0% | 67.8% | +0.001 | -0.011 to +0.013 | $+75.94 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2705 | 44.1% | 38.0% | +0.061 | +0.045 to +0.078 | $+1657.91 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1041 | 63.4% | 50.6% | +0.128 | +0.099 to +0.157 | $+1331.66 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2035 vs market 0.2089 -> **model is sharper**

## 3:30 left (5851 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5792 | 65.8% | 64.6% | +0.012 | +0.001 to +0.023 | $+702.90 | PASSES |
| Lean (bet the side BTC is on now) | 5804 | 72.7% | 72.0% | +0.007 | -0.004 to +0.018 | $+407.65 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3317 | 37.2% | 32.6% | +0.046 | +0.031 to +0.060 | $+1513.62 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 632 | 63.1% | 51.1% | +0.121 | +0.084 to +0.157 | $+763.01 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1880 -> **model is sharper**

## 3:00 left (5953 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5866 | 66.2% | 63.7% | +0.025 | +0.014 to +0.035 | $+1439.87 | PASSES |
| Lean (bet the side BTC is on now) | 5880 | 75.8% | 75.4% | +0.004 | -0.006 to +0.015 | $+242.80 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3738 | 31.7% | 27.9% | +0.038 | +0.026 to +0.051 | $+1426.60 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 217 | 84.3% | 72.2% | +0.121 | +0.072 to +0.170 | $+263.06 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1684 -> **model is sharper**

## 2:00 left (6289 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5868 | 61.9% | 59.4% | +0.025 | +0.015 to +0.034 | $+1441.28 | PASSES |
| Lean (bet the side BTC is on now) | 5788 | 82.3% | 80.1% | +0.022 | +0.012 to +0.031 | $+1257.99 | PASSES |
| Edge (model beats the ask by 3c+) | 4716 | 21.7% | 19.6% | +0.021 | +0.012 to +0.030 | $+990.98 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 175 | 91.4% | 72.7% | +0.187 | +0.145 to +0.229 | $+327.51 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1281 vs market 0.1284 -> **model is sharper**

## 1:00 left (6224 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4645 | 49.5% | 46.5% | +0.030 | +0.021 to +0.039 | $+1380.10 | PASSES |
| Lean (bet the side BTC is on now) | 3872 | 86.7% | 81.7% | +0.050 | +0.039 to +0.060 | $+1927.81 | PASSES |
| Edge (model beats the ask by 3c+) | 5486 | 14.8% | 11.9% | +0.030 | +0.023 to +0.036 | $+1626.18 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0822 vs market 0.0888 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6527, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6525, bias $-1.68, sd $35.30 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7200 | 3698 | 55% | 57% |
| 60%-70% | 6666 | 4044 | 65% | 70% |
| 70%-80% | 5318 | 3617 | 75% | 83% |
| 80%-90% | 10650 | 4886 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6513 | 29665 | 0.1538 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6561 (6513 with decision logging, v16+)
- Markets with a signal: 1883
- Alerts attempted: 865 · delivered: 849 · delivery failed: 16
- Simulated fills (quote available, size not verified): 225
- Expired alerts: 624 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 773 markets, would have won 533, +746.61 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 337 markets, would have won 268, +895.08 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 37 markets, would have won 27, +37.01 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 798/849 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6855 · valid comparisons: 6219
- Missing/untrusted: 145 sampling gaps (>6s hole or <20 samples), 453 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.96, typical gap $17.08, worst $559.71
- Coinbase would have named the wrong winner: 139/6219 (2.2%)
- Rounds settling within $10 of the target: 717, wrong winner 128 (18%)
- Rounds settling within $25 of the target: 1757, wrong winner 135 (8%)
- Rounds settling within $50 of the target: 3095, wrong winner 135 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 848 (goal: 300)
- Simulated paper trades: 225 · no-trade (expired/unconfirmed): 623
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 96/225 = 43% vs break-even 44.7% (price paid + fee)
- Paper P&L after fees: -192.85 at $10 a trade · max drawdown: -263.51

## Ticket speed (measured, not assumed)

- Tickets: 865
- Coinbase trade -> we received it: median 997 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 385)
- Decision -> Discord accepted: median 1622 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 424/848 | 424 | 0 | +559.14 |
| 10s | 381/848 | 467 | 0 | +466.20 |
| 20s | 320/848 | 528 | 0 | +142.14 |
| 30s | 225/848 | 623 | 0 | -192.85 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 624 · loops: 1029434 · loops over 5s: 61 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

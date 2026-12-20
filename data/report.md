# polybot report

Updated 2026-12-20 04:05 UTC | 32330 checkpoints logged | 29884 graded | 6572 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6524 settled rounds observed · 866 alerts (850 delivered) · **226 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 140/6229 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 637
2. **Model vs market accuracy (Brier, lower is better):** model 0.1538 vs market 0.1574 on 6524 rounds -> model sharper
3. **Simulated profit after fees:** -203.45 on 226 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.46 to +0.66
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 226 trades at the live 0.11 coefficient -222.95 · zero fee -79.94. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 425/850 · 10s 382/850 · 20s 321/850 · 30s 226/850
5. **Max drawdown:** -263.51
6. **Loop health and missing data:** 625 runs, stalls over 5s 61/1031084 loops, longest BTC price gap 1162.7s · checks with no market quote 2332/32058 (book fallback used 11203) · bad close samples 146 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 226/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 226/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 521/849 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 226 tickets at every delay (right 96/226): 5s -289.84 · 10s -295.48 · 20s -289.09 · 30s -203.45. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 199, of which right 138/199. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5532 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5487 | 65.9% | 65.6% | +0.003 | -0.009 to +0.015 | $+159.82 | NO EDGE |
| Lean (bet the side BTC is on now) | 5495 | 67.9% | 67.8% | +0.001 | -0.011 to +0.013 | $+54.01 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2707 | 44.1% | 38.0% | +0.061 | +0.044 to +0.078 | $+1648.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1043 | 63.3% | 50.6% | +0.127 | +0.098 to +0.155 | $+1322.09 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2089 -> **model is sharper**

## 3:30 left (5858 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5799 | 65.8% | 64.6% | +0.012 | +0.001 to +0.023 | $+687.12 | PASSES |
| Lean (bet the side BTC is on now) | 5811 | 72.7% | 72.0% | +0.007 | -0.005 to +0.018 | $+380.98 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3321 | 37.2% | 32.6% | +0.046 | +0.031 to +0.060 | $+1513.07 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 632 | 63.1% | 51.1% | +0.121 | +0.084 to +0.157 | $+763.01 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1842 vs market 0.1881 -> **model is sharper**

## 3:00 left (5961 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5874 | 66.2% | 63.7% | +0.025 | +0.014 to +0.035 | $+1456.99 | PASSES |
| Lean (bet the side BTC is on now) | 5888 | 75.8% | 75.4% | +0.004 | -0.007 to +0.014 | $+224.13 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3740 | 31.7% | 27.9% | +0.038 | +0.026 to +0.051 | $+1430.72 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 217 | 84.3% | 72.2% | +0.121 | +0.072 to +0.170 | $+263.06 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1684 -> **model is sharper**

## 2:00 left (6299 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5878 | 61.9% | 59.5% | +0.025 | +0.016 to +0.034 | $+1452.84 | PASSES |
| Lean (bet the side BTC is on now) | 5798 | 82.3% | 80.1% | +0.022 | +0.012 to +0.031 | $+1263.55 | PASSES |
| Edge (model beats the ask by 3c+) | 4724 | 21.7% | 19.6% | +0.021 | +0.012 to +0.031 | $+999.44 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 177 | 91.5% | 72.7% | +0.189 | +0.147 to +0.231 | $+333.99 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1281 vs market 0.1284 -> **model is sharper**

## 1:00 left (6234 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4654 | 49.5% | 46.5% | +0.030 | +0.021 to +0.039 | $+1391.32 | PASSES |
| Lean (bet the side BTC is on now) | 3879 | 86.6% | 81.7% | +0.049 | +0.039 to +0.060 | $+1917.77 | PASSES |
| Edge (model beats the ask by 3c+) | 5495 | 14.8% | 11.9% | +0.030 | +0.023 to +0.036 | $+1631.61 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0823 vs market 0.0888 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6538, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6536, bias $-1.67, sd $35.27 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7214 | 3705 | 55% | 57% |
| 60%-70% | 6671 | 4047 | 65% | 70% |
| 70%-80% | 5323 | 3622 | 75% | 83% |
| 80%-90% | 10665 | 4894 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6524 | 29704 | 0.1538 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6572 (6524 with decision logging, v16+)
- Markets with a signal: 1887
- Alerts attempted: 866 · delivered: 850 · delivery failed: 16
- Simulated fills (quote available, size not verified): 226
- Expired alerts: 624 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 775 markets, would have won 534, +744.18 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 338 markets, would have won 269, +898.95 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 37 markets, would have won 27, +37.01 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 799/850 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6866 · valid comparisons: 6229
- Missing/untrusted: 146 sampling gaps (>6s hole or <20 samples), 453 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.95, typical gap $17.07, worst $559.71
- Coinbase would have named the wrong winner: 140/6229 (2.2%)
- Rounds settling within $10 of the target: 720, wrong winner 129 (18%)
- Rounds settling within $25 of the target: 1761, wrong winner 136 (8%)
- Rounds settling within $50 of the target: 3101, wrong winner 136 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 849 (goal: 300)
- Simulated paper trades: 226 · no-trade (expired/unconfirmed): 623
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 96/226 = 42% vs break-even 44.7% (price paid + fee)
- Paper P&L after fees: -203.45 at $10 a trade · max drawdown: -263.51

## Ticket speed (measured, not assumed)

- Tickets: 866
- Coinbase trade -> we received it: median 997 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 385)
- Decision -> Discord accepted: median 1622 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 425/849 | 424 | 0 | +548.60 |
| 10s | 382/849 | 467 | 0 | +455.60 |
| 20s | 321/849 | 528 | 0 | +131.54 |
| 30s | 226/849 | 623 | 0 | -203.45 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 625 · loops: 1031084 · loops over 5s: 61 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

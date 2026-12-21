# polybot report

Updated 2026-12-21 12:58 UTC | 34107 checkpoints logged | 31313 graded | 6934 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6886 settled rounds observed · 916 alerts (897 delivered) · **235 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 146/6574 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 666
2. **Model vs market accuracy (Brier, lower is better):** model 0.1538 vs market 0.1573 on 6886 rounds -> model sharper
3. **Simulated profit after fees:** -237.19 on 235 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.53 to +0.52
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 235 trades at the live 0.11 coefficient -257.35 · zero fee -109.56. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 442/897 · 10s 393/897 · 20s 330/897 · 30s 235/897
5. **Max drawdown:** -285.32
6. **Loop health and missing data:** 659 runs, stalls over 5s 65/1087167 loops, longest BTC price gap 1162.7s · checks with no market quote 2685/33835 (book fallback used 11626) · bad close samples 152 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 235/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 235/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 551/896 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 235 tickets at every delay (right 99/235): 5s -331.03 · 10s -336.71 · 20s -322.83 · 30s -237.19. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 207, of which right 141/207. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5760 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5714 | 65.9% | 65.5% | +0.005 | -0.007 to +0.017 | $+268.39 | NO EDGE |
| Lean (bet the side BTC is on now) | 5723 | 67.9% | 67.7% | +0.003 | -0.009 to +0.015 | $+156.39 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2836 | 44.4% | 38.2% | +0.063 | +0.046 to +0.079 | $+1774.01 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1104 | 63.4% | 50.6% | +0.128 | +0.100 to +0.156 | $+1410.94 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2095 -> **model is sharper**

## 3:30 left (6101 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6041 | 65.9% | 64.5% | +0.014 | +0.003 to +0.025 | $+843.97 | PASSES |
| Lean (bet the side BTC is on now) | 6054 | 72.6% | 71.9% | +0.007 | -0.003 to +0.018 | $+453.30 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3453 | 37.6% | 32.8% | +0.047 | +0.033 to +0.061 | $+1629.09 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 663 | 63.5% | 51.1% | +0.124 | +0.088 to +0.160 | $+821.83 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1883 -> **model is sharper**

## 3:00 left (6221 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6133 | 66.1% | 63.7% | +0.025 | +0.014 to +0.035 | $+1506.48 | PASSES |
| Lean (bet the side BTC is on now) | 6148 | 75.8% | 75.2% | +0.006 | -0.004 to +0.017 | $+389.15 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3896 | 31.8% | 28.1% | +0.037 | +0.024 to +0.049 | $+1435.06 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 222 | 84.2% | 72.3% | +0.120 | +0.072 to +0.168 | $+265.92 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1681 -> **model is sharper**

## 2:00 left (6652 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6219 | 62.0% | 59.5% | +0.026 | +0.017 to +0.034 | $+1589.44 | PASSES |
| Lean (bet the side BTC is on now) | 6134 | 82.3% | 80.0% | +0.023 | +0.014 to +0.032 | $+1407.03 | PASSES |
| Edge (model beats the ask by 3c+) | 4971 | 21.7% | 19.8% | +0.019 | +0.010 to +0.029 | $+961.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 194 | 91.2% | 72.5% | +0.187 | +0.147 to +0.228 | $+363.67 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1285 vs market 0.1285 -> **model is sharper**

## 1:00 left (6579 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4930 | 49.6% | 46.6% | +0.030 | +0.022 to +0.039 | $+1493.06 | PASSES |
| Lean (bet the side BTC is on now) | 4112 | 86.6% | 81.6% | +0.049 | +0.039 to +0.060 | $+2030.89 | PASSES |
| Edge (model beats the ask by 3c+) | 5785 | 14.8% | 11.9% | +0.029 | +0.023 to +0.036 | $+1700.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0827 vs market 0.0889 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6900, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6898, bias $-1.44, sd $35.13 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7623 | 3909 | 55% | 57% |
| 60%-70% | 6959 | 4243 | 65% | 70% |
| 70%-80% | 5564 | 3799 | 75% | 83% |
| 80%-90% | 11156 | 5139 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6886 | 31133 | 0.1538 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6934 (6886 with decision logging, v16+)
- Markets with a signal: 1994
- Alerts attempted: 916 · delivered: 897 · delivery failed: 19
- Simulated fills (quote available, size not verified): 235
- Expired alerts: 662 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 811 markets, would have won 558, +769.13 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 365 markets, would have won 292, +979.71 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 38 markets, would have won 28, +40.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 846/897 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7240 · valid comparisons: 6574
- Missing/untrusted: 152 sampling gaps (>6s hole or <20 samples), 476 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.81, typical gap $16.64, worst $559.71
- Coinbase would have named the wrong winner: 146/6574 (2.2%)
- Rounds settling within $10 of the target: 775, wrong winner 135 (17%)
- Rounds settling within $25 of the target: 1901, wrong winner 142 (7%)
- Rounds settling within $50 of the target: 3326, wrong winner 142 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 896 (goal: 300)
- Simulated paper trades: 235 · no-trade (expired/unconfirmed): 661
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 99/235 = 42% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -237.19 at $10 a trade · max drawdown: -285.32

## Ticket speed (measured, not assumed)

- Tickets: 916
- Coinbase trade -> we received it: median 997 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 385)
- Decision -> Discord accepted: median 1621 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 442/896 | 454 | 0 | +487.76 |
| 10s | 393/896 | 503 | 0 | +393.66 |
| 20s | 330/896 | 566 | 0 | +97.80 |
| 30s | 235/896 | 661 | 0 | -237.19 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 659 · loops: 1087167 · loops over 5s: 65 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

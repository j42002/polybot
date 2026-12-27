# polybot report

Updated 2026-12-27 08:52 UTC | 41618 checkpoints logged | 37614 graded | 8457 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8409 settled rounds observed · 1127 alerts (1099 delivered) · **282 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 167/8028 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 828
2. **Model vs market accuracy (Brier, lower is better):** model 0.1541 vs market 0.1576 on 8409 rounds -> model sharper
3. **Simulated profit after fees:** -290.09 on 282 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.42 to +0.37
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 282 trades at the live 0.11 coefficient -314.02 · zero fee -138.76. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 555/1099 · 10s 485/1099 · 20s 384/1099 · 30s 282/1099
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 806 runs, stalls over 5s 84/1329662 loops, longest BTC price gap 1162.7s · checks with no market quote 3890/41346 (book fallback used 14038) · bad close samples 180 · undelivered alerts 28 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 282/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 282/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 675/1098 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 282 tickets at every delay (right 118/282): 5s -388.91 · 10s -395.29 · 20s -377.86 · 30s -290.09. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 273, of which right 186/273. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6820 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6773 | 66.0% | 65.3% | +0.007 | -0.004 to +0.018 | $+458.48 | NO EDGE |
| Lean (bet the side BTC is on now) | 6783 | 67.8% | 67.5% | +0.003 | -0.008 to +0.014 | $+204.41 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3347 | 45.1% | 38.6% | +0.065 | +0.050 to +0.080 | $+2174.11 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1327 | 63.9% | 50.7% | +0.132 | +0.106 to +0.157 | $+1745.64 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2102 -> **model is sharper**

## 3:30 left (7251 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7188 | 65.9% | 64.2% | +0.017 | +0.007 to +0.027 | $+1224.19 | PASSES |
| Lean (bet the side BTC is on now) | 7203 | 72.5% | 71.7% | +0.008 | -0.002 to +0.018 | $+590.74 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4088 | 38.1% | 33.3% | +0.048 | +0.035 to +0.061 | $+1978.62 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 816 | 62.6% | 50.9% | +0.118 | +0.085 to +0.150 | $+960.28 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1887 -> **model is sharper**

## 3:00 left (7438 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7345 | 66.0% | 63.4% | +0.026 | +0.016 to +0.035 | $+1892.33 | PASSES |
| Lean (bet the side BTC is on now) | 7361 | 75.6% | 74.9% | +0.007 | -0.002 to +0.016 | $+517.91 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4579 | 32.2% | 28.4% | +0.037 | +0.026 to +0.049 | $+1712.23 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 266 | 85.3% | 72.1% | +0.132 | +0.090 to +0.175 | $+352.35 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1665 vs market 0.1688 -> **model is sharper**

## 2:00 left (8072 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7584 | 61.9% | 59.5% | +0.025 | +0.017 to +0.033 | $+1879.34 | PASSES |
| Lean (bet the side BTC is on now) | 7479 | 81.7% | 79.7% | +0.021 | +0.012 to +0.029 | $+1536.85 | PASSES |
| Edge (model beats the ask by 3c+) | 6005 | 22.3% | 20.1% | +0.022 | +0.014 to +0.031 | $+1328.19 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 236 | 89.8% | 72.3% | +0.175 | +0.136 to +0.214 | $+413.10 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1306 vs market 0.1309 -> **model is sharper**

## 1:00 left (8033 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6089 | 50.4% | 47.4% | +0.031 | +0.023 to +0.038 | $+1858.47 | PASSES |
| Lean (bet the side BTC is on now) | 5104 | 86.8% | 81.7% | +0.051 | +0.042 to +0.060 | $+2589.26 | PASSES |
| Edge (model beats the ask by 3c+) | 7069 | 14.7% | 11.9% | +0.027 | +0.021 to +0.033 | $+1932.19 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0834 vs market 0.0890 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8423, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=8421, bias $-1.40, sd $32.67 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9231 | 4727 | 55% | 57% |
| 60%-70% | 8362 | 5119 | 65% | 71% |
| 70%-80% | 6663 | 4574 | 75% | 83% |
| 80%-90% | 13347 | 6204 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8409 | 37434 | 0.1541 | 0.1576 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8457 (8409 with decision logging, v16+)
- Markets with a signal: 2422
- Alerts attempted: 1127 · delivered: 1099 · delivery failed: 28
- Simulated fills (quote available, size not verified): 282
- Expired alerts: 817 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 970 markets, would have won 668, +918.01 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 428 markets, would have won 342, +1149.18 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 54 markets, would have won 44, +95.41 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1044/1099 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8856 · valid comparisons: 8028
- Missing/untrusted: 180 sampling gaps (>6s hole or <20 samples), 610 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.69, typical gap $15.11, worst $559.71
- Coinbase would have named the wrong winner: 167/8028 (2.1%)
- Rounds settling within $10 of the target: 1007, wrong winner 156 (15%)
- Rounds settling within $25 of the target: 2444, wrong winner 163 (7%)
- Rounds settling within $50 of the target: 4224, wrong winner 163 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1098 (goal: 300)
- Simulated paper trades: 282 · no-trade (expired/unconfirmed): 816
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 118/282 = 42% vs break-even 45.7% (price paid + fee)
- Paper P&L after fees: -290.09 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1127
- Coinbase trade -> we received it: median 1002 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1614 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 555/1098 | 543 | 0 | +662.16 |
| 10s | 485/1098 | 613 | 0 | +472.93 |
| 20s | 384/1098 | 714 | 0 | +16.17 |
| 30s | 282/1098 | 816 | 0 | -290.09 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 806 · loops: 1329662 · loops over 5s: 84 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

# polybot report

Updated 2026-12-30 08:57 UTC | 45480 checkpoints logged | 40242 graded | 9235 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9187 settled rounds observed · 1194 alerts (1161 delivered) · **303 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 180/8773 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 906
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1572 on 9187 rounds -> model sharper
3. **Simulated profit after fees:** -320.07 on 303 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.39 to +0.28
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 303 trades at the live 0.11 coefficient -345.79 · zero fee -157.32. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 598/1161 · 10s 524/1161 · 20s 409/1161 · 30s 303/1161
5. **Max drawdown:** -393.37
6. **Loop health and missing data:** 881 runs, stalls over 5s 94/1453379 loops, longest BTC price gap 1162.7s · checks with no market quote 5127/45208 (book fallback used 14580) · bad close samples 193 · undelivered alerts 33 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 303/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 303/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 710/1160 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 303 tickets at every delay (right 127/303): 5s -409.51 · 10s -416.13 · 20s -403.73 · 30s -320.07. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 295, of which right 201/295. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7157 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7109 | 65.9% | 65.3% | +0.006 | -0.005 to +0.017 | $+435.22 | NO EDGE |
| Lean (bet the side BTC is on now) | 7120 | 67.9% | 67.6% | +0.003 | -0.007 to +0.014 | $+229.31 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3497 | 45.1% | 38.6% | +0.065 | +0.050 to +0.080 | $+2264.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1386 | 64.1% | 50.7% | +0.134 | +0.109 to +0.159 | $+1858.21 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2099 -> **model is sharper**

## 3:30 left (7653 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7590 | 65.9% | 64.2% | +0.017 | +0.007 to +0.026 | $+1258.78 | PASSES |
| Lean (bet the side BTC is on now) | 7605 | 72.5% | 71.7% | +0.008 | -0.002 to +0.018 | $+609.69 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4299 | 38.4% | 33.4% | +0.049 | +0.037 to +0.062 | $+2115.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 873 | 62.4% | 50.9% | +0.116 | +0.084 to +0.147 | $+1008.86 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1887 -> **model is sharper**

## 3:00 left (7883 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7786 | 66.0% | 63.5% | +0.026 | +0.017 to +0.035 | $+2010.88 | PASSES |
| Lean (bet the side BTC is on now) | 7800 | 75.8% | 74.9% | +0.009 | -0.000 to +0.018 | $+674.01 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4842 | 32.3% | 28.4% | +0.039 | +0.028 to +0.050 | $+1870.43 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 279 | 86.0% | 72.2% | +0.138 | +0.097 to +0.179 | $+385.32 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1683 -> **model is sharper**

## 2:00 left (8767 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8235 | 61.6% | 59.3% | +0.023 | +0.015 to +0.031 | $+1910.95 | PASSES |
| Lean (bet the side BTC is on now) | 8116 | 81.7% | 79.7% | +0.021 | +0.013 to +0.028 | $+1666.35 | PASSES |
| Edge (model beats the ask by 3c+) | 6538 | 22.6% | 20.1% | +0.024 | +0.016 to +0.033 | $+1597.84 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 259 | 90.3% | 72.1% | +0.183 | +0.146 to +0.219 | $+473.00 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1307 vs market 0.1313 -> **model is sharper**

## 1:00 left (8782 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6648 | 50.4% | 47.2% | +0.032 | +0.025 to +0.039 | $+2126.18 | PASSES |
| Lean (bet the side BTC is on now) | 5575 | 86.5% | 81.5% | +0.050 | +0.042 to +0.059 | $+2809.60 | PASSES |
| Edge (model beats the ask by 3c+) | 7738 | 14.8% | 12.0% | +0.028 | +0.022 to +0.034 | $+2172.12 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0843 vs market 0.0906 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9201, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9199, bias $-1.36, sd $31.58 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9808 | 5054 | 55% | 57% |
| 60%-70% | 8892 | 5472 | 65% | 71% |
| 70%-80% | 7123 | 4913 | 75% | 83% |
| 80%-90% | 14408 | 6750 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9187 | 40062 | 0.1535 | 0.1572 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9235 (9187 with decision logging, v16+)
- Markets with a signal: 2563
- Alerts attempted: 1194 · delivered: 1161 · delivery failed: 33
- Simulated fills (quote available, size not verified): 303
- Expired alerts: 858 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1027 markets, would have won 714, +1030.88 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 447 markets, would have won 359, +1210.10 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1106/1161 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9679 · valid comparisons: 8773
- Missing/untrusted: 193 sampling gaps (>6s hole or <20 samples), 675 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.63, typical gap $14.49, worst $559.71
- Coinbase would have named the wrong winner: 180/8773 (2.1%)
- Rounds settling within $10 of the target: 1145, wrong winner 169 (15%)
- Rounds settling within $25 of the target: 2726, wrong winner 176 (6%)
- Rounds settling within $50 of the target: 4685, wrong winner 176 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1160 (goal: 300)
- Simulated paper trades: 303 · no-trade (expired/unconfirmed): 857
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 127/303 = 42% vs break-even 45.7% (price paid + fee)
- Paper P&L after fees: -320.07 at $10 a trade · max drawdown: -393.37

## Ticket speed (measured, not assumed)

- Tickets: 1194
- Coinbase trade -> we received it: median 1005 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 236s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 598/1160 | 562 | 0 | +717.00 |
| 10s | 524/1160 | 636 | 0 | +517.35 |
| 20s | 409/1160 | 751 | 0 | +33.43 |
| 30s | 303/1160 | 857 | 0 | -320.07 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 881 · loops: 1453379 · loops over 5s: 94 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

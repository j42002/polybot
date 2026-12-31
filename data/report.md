# polybot report

Updated 2026-12-31 02:07 UTC | 46422 checkpoints logged | 41010 graded | 9425 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9377 settled rounds observed · 1222 alerts (1187 delivered) · **307 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 182/8956 valid rounds (2.0%) where Coinbase points at the wrong winner · missing 921
2. **Model vs market accuracy (Brier, lower is better):** model 0.1533 vs market 0.1571 on 9377 rounds -> model sharper
3. **Simulated profit after fees:** -341.70 on 307 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.44 to +0.21
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 307 trades at the live 0.11 coefficient -367.82 · zero fee -176.49. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 615/1187 · 10s 538/1187 · 20s 413/1187 · 30s 307/1187
5. **Max drawdown:** -393.37
6. **Loop health and missing data:** 899 runs, stalls over 5s 96/1483070 loops, longest BTC price gap 1162.7s · checks with no market quote 5299/46150 (book fallback used 14831) · bad close samples 196 · undelivered alerts 35 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 307/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 307/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 725/1186 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 307 tickets at every delay (right 128/307): 5s -429.12 · 10s -437.60 · 20s -425.36 · 30s -341.70. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 308, of which right 208/308. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7286 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7238 | 66.0% | 65.3% | +0.007 | -0.004 to +0.017 | $+493.00 | NO EDGE |
| Lean (bet the side BTC is on now) | 7249 | 68.0% | 67.6% | +0.004 | -0.006 to +0.015 | $+297.24 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3562 | 45.1% | 38.6% | +0.065 | +0.050 to +0.080 | $+2310.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1411 | 64.1% | 50.7% | +0.133 | +0.109 to +0.158 | $+1883.14 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2096 -> **model is sharper**

## 3:30 left (7787 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7723 | 65.7% | 64.2% | +0.015 | +0.006 to +0.025 | $+1188.82 | PASSES |
| Lean (bet the side BTC is on now) | 7738 | 72.5% | 71.7% | +0.008 | -0.002 to +0.018 | $+628.26 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4375 | 38.3% | 33.4% | +0.048 | +0.036 to +0.061 | $+2111.85 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 893 | 62.5% | 51.0% | +0.115 | +0.084 to +0.146 | $+1027.57 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1842 vs market 0.1885 -> **model is sharper**

## 3:00 left (8025 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7925 | 65.9% | 63.5% | +0.025 | +0.016 to +0.034 | $+1962.83 | PASSES |
| Lean (bet the side BTC is on now) | 7939 | 75.7% | 74.9% | +0.009 | -0.001 to +0.018 | $+675.30 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4933 | 32.4% | 28.5% | +0.039 | +0.028 to +0.050 | $+1911.53 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 284 | 85.9% | 72.2% | +0.137 | +0.097 to +0.178 | $+389.44 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1685 -> **model is sharper**

## 2:00 left (8947 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8396 | 61.6% | 59.2% | +0.023 | +0.016 to +0.031 | $+1970.79 | PASSES |
| Lean (bet the side BTC is on now) | 8273 | 81.7% | 79.6% | +0.021 | +0.013 to +0.029 | $+1713.84 | PASSES |
| Edge (model beats the ask by 3c+) | 6674 | 22.6% | 20.1% | +0.024 | +0.016 to +0.032 | $+1633.42 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 265 | 90.6% | 72.1% | +0.185 | +0.149 to +0.220 | $+489.05 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1306 vs market 0.1313 -> **model is sharper**

## 1:00 left (8965 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6781 | 50.4% | 47.2% | +0.032 | +0.025 to +0.039 | $+2160.48 | PASSES |
| Lean (bet the side BTC is on now) | 5685 | 86.5% | 81.4% | +0.051 | +0.042 to +0.060 | $+2893.85 | PASSES |
| Edge (model beats the ask by 3c+) | 7898 | 14.8% | 11.9% | +0.028 | +0.023 to +0.034 | $+2236.40 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0842 vs market 0.0907 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9391, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9389, bias $-1.31, sd $31.39 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9999 | 5156 | 55% | 57% |
| 60%-70% | 9063 | 5571 | 65% | 71% |
| 70%-80% | 7264 | 5016 | 75% | 83% |
| 80%-90% | 14673 | 6882 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9377 | 40830 | 0.1533 | 0.1571 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9425 (9377 with decision logging, v16+)
- Markets with a signal: 2614
- Alerts attempted: 1222 · delivered: 1187 · delivery failed: 35
- Simulated fills (quote available, size not verified): 307
- Expired alerts: 880 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1051 markets, would have won 731, +1054.79 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 450 markets, would have won 362, +1223.49 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1129/1187 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9877 · valid comparisons: 8956
- Missing/untrusted: 196 sampling gaps (>6s hole or <20 samples), 687 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.61, typical gap $14.34, worst $559.71
- Coinbase would have named the wrong winner: 182/8956 (2.0%)
- Rounds settling within $10 of the target: 1167, wrong winner 171 (15%)
- Rounds settling within $25 of the target: 2784, wrong winner 178 (6%)
- Rounds settling within $50 of the target: 4788, wrong winner 178 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1186 (goal: 300)
- Simulated paper trades: 307 · no-trade (expired/unconfirmed): 879
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 128/307 = 42% vs break-even 45.5% (price paid + fee)
- Paper P&L after fees: -341.70 at $10 a trade · max drawdown: -393.37

## Ticket speed (measured, not assumed)

- Tickets: 1222
- Coinbase trade -> we received it: median 1005 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1618 ms (worst 10698)
- Time left on the timer when sent: median 236s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 615/1186 | 571 | 0 | +687.23 |
| 10s | 538/1186 | 648 | 0 | +502.02 |
| 20s | 413/1186 | 773 | 0 | +11.80 |
| 30s | 307/1186 | 879 | 0 | -341.70 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 899 · loops: 1483070 · loops over 5s: 96 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

# polybot report

Updated 2026-12-30 01:20 UTC | 45065 checkpoints logged | 39945 graded | 9152 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9104 settled rounds observed · 1187 alerts (1155 delivered) · **299 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 179/8693 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 898
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1574 on 9104 rounds -> model sharper
3. **Simulated profit after fees:** -314.68 on 299 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.40 to +0.30
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 299 trades at the live 0.11 coefficient -340.06 · zero fee -154.12. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 592/1155 · 10s 519/1155 · 20s 405/1155 · 30s 299/1155
5. **Max drawdown:** -393.37
6. **Loop health and missing data:** 873 runs, stalls over 5s 92/1440186 loops, longest BTC price gap 1162.7s · checks with no market quote 5007/44793 (book fallback used 14511) · bad close samples 192 · undelivered alerts 32 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 299/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 299/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 706/1154 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 299 tickets at every delay (right 125/299): 5s -407.51 · 10s -414.13 · 20s -400.23 · 30s -314.68. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 293, of which right 199/293. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7114 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7066 | 65.9% | 65.3% | +0.006 | -0.005 to +0.016 | $+406.54 | NO EDGE |
| Lean (bet the side BTC is on now) | 7077 | 67.9% | 67.6% | +0.003 | -0.008 to +0.014 | $+214.23 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3481 | 45.1% | 38.6% | +0.065 | +0.050 to +0.080 | $+2254.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1382 | 64.1% | 50.7% | +0.134 | +0.109 to +0.159 | $+1848.52 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2100 -> **model is sharper**

## 3:30 left (7604 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7541 | 65.9% | 64.2% | +0.016 | +0.007 to +0.026 | $+1241.77 | PASSES |
| Lean (bet the side BTC is on now) | 7556 | 72.4% | 71.7% | +0.007 | -0.002 to +0.017 | $+558.04 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4276 | 38.3% | 33.4% | +0.049 | +0.037 to +0.062 | $+2110.16 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 865 | 62.5% | 50.9% | +0.117 | +0.085 to +0.148 | $+1009.11 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1845 vs market 0.1890 -> **model is sharper**

## 3:00 left (7831 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7734 | 66.0% | 63.5% | +0.025 | +0.016 to +0.035 | $+1968.49 | PASSES |
| Lean (bet the side BTC is on now) | 7749 | 75.7% | 74.9% | +0.008 | -0.001 to +0.017 | $+607.26 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4810 | 32.3% | 28.4% | +0.039 | +0.028 to +0.050 | $+1875.33 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 277 | 85.9% | 72.2% | +0.137 | +0.096 to +0.178 | $+380.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1686 -> **model is sharper**

## 2:00 left (8693 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8165 | 61.6% | 59.3% | +0.024 | +0.016 to +0.031 | $+1921.54 | PASSES |
| Lean (bet the side BTC is on now) | 8050 | 81.7% | 79.7% | +0.020 | +0.012 to +0.028 | $+1649.51 | PASSES |
| Edge (model beats the ask by 3c+) | 6480 | 22.6% | 20.1% | +0.025 | +0.016 to +0.033 | $+1587.99 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 257 | 90.3% | 72.1% | +0.182 | +0.145 to +0.219 | $+467.97 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1307 vs market 0.1314 -> **model is sharper**

## 1:00 left (8703 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6594 | 50.3% | 47.1% | +0.032 | +0.024 to +0.039 | $+2099.38 | PASSES |
| Lean (bet the side BTC is on now) | 5530 | 86.6% | 81.5% | +0.051 | +0.042 to +0.059 | $+2793.34 | PASSES |
| Edge (model beats the ask by 3c+) | 7668 | 14.8% | 12.0% | +0.028 | +0.022 to +0.034 | $+2148.49 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0841 vs market 0.0904 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9118, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9116, bias $-1.38, sd $31.69 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9737 | 5017 | 55% | 57% |
| 60%-70% | 8842 | 5437 | 65% | 71% |
| 70%-80% | 7068 | 4875 | 75% | 83% |
| 80%-90% | 14287 | 6692 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9104 | 39765 | 0.1536 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9152 (9104 with decision logging, v16+)
- Markets with a signal: 2548
- Alerts attempted: 1187 · delivered: 1155 · delivery failed: 32
- Simulated fills (quote available, size not verified): 299
- Expired alerts: 856 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1020 markets, would have won 709, +1024.96 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 446 markets, would have won 359, +1213.81 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1100/1155 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9591 · valid comparisons: 8693
- Missing/untrusted: 192 sampling gaps (>6s hole or <20 samples), 668 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.64, typical gap $14.55, worst $559.71
- Coinbase would have named the wrong winner: 179/8693 (2.1%)
- Rounds settling within $10 of the target: 1131, wrong winner 168 (15%)
- Rounds settling within $25 of the target: 2700, wrong winner 175 (6%)
- Rounds settling within $50 of the target: 4642, wrong winner 175 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1154 (goal: 300)
- Simulated paper trades: 299 · no-trade (expired/unconfirmed): 855
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 125/299 = 42% vs break-even 45.7% (price paid + fee)
- Paper P&L after fees: -314.68 at $10 a trade · max drawdown: -393.37

## Ticket speed (measured, not assumed)

- Tickets: 1187
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1615 ms (worst 10698)
- Time left on the timer when sent: median 236s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 592/1154 | 562 | 0 | +700.00 |
| 10s | 519/1154 | 635 | 0 | +506.64 |
| 20s | 405/1154 | 749 | 0 | +36.93 |
| 30s | 299/1154 | 855 | 0 | -314.68 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 873 · loops: 1440186 · loops over 5s: 92 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

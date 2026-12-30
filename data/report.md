# polybot report

Updated 2026-12-30 02:17 UTC | 45116 checkpoints logged | 39985 graded | 9162 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9114 settled rounds observed · 1188 alerts (1156 delivered) · **299 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 179/8702 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 900
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1573 on 9114 rounds -> model sharper
3. **Simulated profit after fees:** -314.68 on 299 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.40 to +0.30
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 299 trades at the live 0.11 coefficient -340.06 · zero fee -154.12. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 593/1156 · 10s 520/1156 · 20s 406/1156 · 30s 300/1156
5. **Max drawdown:** -393.37
6. **Loop health and missing data:** 874 runs, stalls over 5s 92/1441836 loops, longest BTC price gap 1162.7s · checks with no market quote 5016/44844 (book fallback used 14516) · bad close samples 192 · undelivered alerts 32 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 299/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 299/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 706/1154 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 299 tickets at every delay (right 125/299): 5s -407.51 · 10s -414.13 · 20s -400.23 · 30s -314.68. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 293, of which right 199/293. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7121 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7073 | 65.9% | 65.3% | +0.006 | -0.005 to +0.016 | $+408.51 | NO EDGE |
| Lean (bet the side BTC is on now) | 7084 | 67.9% | 67.5% | +0.003 | -0.008 to +0.014 | $+219.10 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3482 | 45.1% | 38.6% | +0.065 | +0.050 to +0.080 | $+2252.23 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1382 | 64.1% | 50.7% | +0.134 | +0.109 to +0.159 | $+1848.52 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2100 -> **model is sharper**

## 3:30 left (7611 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7548 | 65.9% | 64.2% | +0.017 | +0.007 to +0.026 | $+1247.67 | PASSES |
| Lean (bet the side BTC is on now) | 7563 | 72.4% | 71.7% | +0.008 | -0.002 to +0.017 | $+580.25 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4279 | 38.4% | 33.4% | +0.050 | +0.037 to +0.062 | $+2118.87 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 866 | 62.6% | 50.9% | +0.117 | +0.086 to +0.148 | $+1014.17 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1889 -> **model is sharper**

## 3:00 left (7838 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7741 | 66.0% | 63.5% | +0.026 | +0.016 to +0.035 | $+1976.28 | PASSES |
| Lean (bet the side BTC is on now) | 7756 | 75.7% | 74.9% | +0.008 | -0.001 to +0.017 | $+629.46 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4812 | 32.3% | 28.4% | +0.039 | +0.028 to +0.050 | $+1875.91 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 277 | 85.9% | 72.2% | +0.137 | +0.096 to +0.178 | $+380.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1686 -> **model is sharper**

## 2:00 left (8703 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8174 | 61.6% | 59.3% | +0.024 | +0.016 to +0.031 | $+1924.48 | PASSES |
| Lean (bet the side BTC is on now) | 8059 | 81.7% | 79.7% | +0.021 | +0.013 to +0.029 | $+1657.16 | PASSES |
| Edge (model beats the ask by 3c+) | 6486 | 22.6% | 20.1% | +0.024 | +0.016 to +0.033 | $+1588.07 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 259 | 90.3% | 72.1% | +0.183 | +0.146 to +0.219 | $+473.00 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1307 vs market 0.1313 -> **model is sharper**

## 1:00 left (8712 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6600 | 50.3% | 47.2% | +0.032 | +0.024 to +0.039 | $+2096.55 | PASSES |
| Lean (bet the side BTC is on now) | 5534 | 86.6% | 81.5% | +0.050 | +0.042 to +0.059 | $+2790.73 | PASSES |
| Edge (model beats the ask by 3c+) | 7677 | 14.8% | 12.0% | +0.028 | +0.022 to +0.034 | $+2156.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0841 vs market 0.0904 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9128, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9126, bias $-1.37, sd $31.68 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9752 | 5024 | 55% | 57% |
| 60%-70% | 8845 | 5439 | 65% | 71% |
| 70%-80% | 7075 | 4879 | 75% | 83% |
| 80%-90% | 14302 | 6699 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9114 | 39805 | 0.1536 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9162 (9114 with decision logging, v16+)
- Markets with a signal: 2551
- Alerts attempted: 1188 · delivered: 1156 · delivery failed: 32
- Simulated fills (quote available, size not verified): 300
- Expired alerts: 856 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1023 markets, would have won 712, +1035.05 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 446 markets, would have won 359, +1213.81 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1101/1156 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9602 · valid comparisons: 8702
- Missing/untrusted: 192 sampling gaps (>6s hole or <20 samples), 670 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.64, typical gap $14.54, worst $559.71
- Coinbase would have named the wrong winner: 179/8702 (2.1%)
- Rounds settling within $10 of the target: 1132, wrong winner 168 (15%)
- Rounds settling within $25 of the target: 2703, wrong winner 175 (6%)
- Rounds settling within $50 of the target: 4646, wrong winner 175 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1154 (goal: 300)
- Simulated paper trades: 299 · no-trade (expired/unconfirmed): 855
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 125/299 = 42% vs break-even 45.7% (price paid + fee)
- Paper P&L after fees: -314.68 at $10 a trade · max drawdown: -393.37

## Ticket speed (measured, not assumed)

- Tickets: 1188
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1615 ms (worst 10698)
- Time left on the timer when sent: median 237s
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

- Runs: 874 · loops: 1441836 · loops over 5s: 92 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

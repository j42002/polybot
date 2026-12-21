# polybot report

Updated 2026-12-21 09:09 UTC | 33902 checkpoints logged | 31175 graded | 6892 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6844 settled rounds observed · 914 alerts (895 delivered) · **234 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 144/6535 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 661
2. **Model vs market accuracy (Brier, lower is better):** model 0.1538 vs market 0.1573 on 6844 rounds -> model sharper
3. **Simulated profit after fees:** -226.74 on 234 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.50 to +0.56
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 234 trades at the live 0.11 coefficient -246.83 · zero fee -99.56. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 440/895 · 10s 392/895 · 20s 329/895 · 30s 234/895
5. **Max drawdown:** -274.87
6. **Loop health and missing data:** 655 runs, stalls over 5s 65/1080567 loops, longest BTC price gap 1162.7s · checks with no market quote 2614/33630 (book fallback used 11605) · bad close samples 151 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 234/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 234/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 551/894 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 234 tickets at every delay (right 99/234): 5s -320.58 · 10s -326.26 · 20s -312.38 · 30s -226.74. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 206, of which right 141/206. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5746 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5700 | 65.9% | 65.5% | +0.005 | -0.007 to +0.016 | $+262.95 | NO EDGE |
| Lean (bet the side BTC is on now) | 5709 | 67.9% | 67.7% | +0.003 | -0.009 to +0.014 | $+148.65 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2832 | 44.5% | 38.2% | +0.063 | +0.046 to +0.079 | $+1778.55 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1103 | 63.5% | 50.6% | +0.128 | +0.100 to +0.156 | $+1415.78 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2095 -> **model is sharper**

## 3:30 left (6083 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6023 | 65.9% | 64.5% | +0.014 | +0.003 to +0.025 | $+840.55 | PASSES |
| Lean (bet the side BTC is on now) | 6036 | 72.6% | 71.9% | +0.008 | -0.003 to +0.019 | $+457.86 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3446 | 37.6% | 32.8% | +0.047 | +0.033 to +0.062 | $+1635.82 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 661 | 63.7% | 51.1% | +0.126 | +0.090 to +0.161 | $+830.18 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1883 -> **model is sharper**

## 3:00 left (6196 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6109 | 66.1% | 63.6% | +0.024 | +0.014 to +0.034 | $+1475.92 | PASSES |
| Lean (bet the side BTC is on now) | 6123 | 75.8% | 75.2% | +0.006 | -0.004 to +0.016 | $+368.42 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3880 | 31.7% | 28.1% | +0.037 | +0.024 to +0.049 | $+1426.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 221 | 84.2% | 72.2% | +0.119 | +0.071 to +0.168 | $+263.41 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1682 -> **model is sharper**

## 2:00 left (6611 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6181 | 62.1% | 59.5% | +0.026 | +0.017 to +0.035 | $+1597.67 | PASSES |
| Lean (bet the side BTC is on now) | 6096 | 82.3% | 80.0% | +0.023 | +0.014 to +0.032 | $+1406.68 | PASSES |
| Edge (model beats the ask by 3c+) | 4944 | 21.8% | 19.8% | +0.020 | +0.011 to +0.029 | $+995.18 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 193 | 91.2% | 72.5% | +0.187 | +0.146 to +0.228 | $+360.39 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1283 vs market 0.1285 -> **model is sharper**

## 1:00 left (6539 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4900 | 49.6% | 46.6% | +0.030 | +0.021 to +0.038 | $+1458.49 | PASSES |
| Lean (bet the side BTC is on now) | 4088 | 86.6% | 81.6% | +0.049 | +0.039 to +0.060 | $+2017.60 | PASSES |
| Edge (model beats the ask by 3c+) | 5752 | 14.8% | 11.9% | +0.029 | +0.023 to +0.036 | $+1690.50 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0827 vs market 0.0888 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6858, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6856, bias $-1.44, sd $35.22 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7589 | 3887 | 55% | 57% |
| 60%-70% | 6934 | 4225 | 65% | 70% |
| 70%-80% | 5540 | 3777 | 75% | 83% |
| 80%-90% | 11101 | 5107 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6844 | 30995 | 0.1538 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6892 (6844 with decision logging, v16+)
- Markets with a signal: 1989
- Alerts attempted: 914 · delivered: 895 · delivery failed: 19
- Simulated fills (quote available, size not verified): 234
- Expired alerts: 661 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 810 markets, would have won 557, +766.62 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 363 markets, would have won 291, +981.06 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 38 markets, would have won 28, +40.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 844/895 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7196 · valid comparisons: 6535
- Missing/untrusted: 151 sampling gaps (>6s hole or <20 samples), 472 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.82, typical gap $16.69, worst $559.71
- Coinbase would have named the wrong winner: 144/6535 (2.2%)
- Rounds settling within $10 of the target: 771, wrong winner 133 (17%)
- Rounds settling within $25 of the target: 1888, wrong winner 140 (7%)
- Rounds settling within $50 of the target: 3300, wrong winner 140 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 894 (goal: 300)
- Simulated paper trades: 234 · no-trade (expired/unconfirmed): 660
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 99/234 = 42% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -226.74 at $10 a trade · max drawdown: -274.87

## Ticket speed (measured, not assumed)

- Tickets: 914
- Coinbase trade -> we received it: median 997 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 385)
- Decision -> Discord accepted: median 1620 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 440/894 | 454 | 0 | +508.83 |
| 10s | 392/894 | 502 | 0 | +404.11 |
| 20s | 329/894 | 565 | 0 | +108.25 |
| 30s | 234/894 | 660 | 0 | -226.74 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 655 · loops: 1080567 · loops over 5s: 65 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

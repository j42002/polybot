# polybot report

Updated 2026-12-02 10:15 UTC | 9463 checkpoints logged | 9147 graded | 1927 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1879 settled rounds observed · 313 alerts (307 delivered) · **99 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 66/1829 valid rounds (3.6%) where Coinbase points at the wrong winner · missing 103
2. **Model vs market accuracy (Brier, lower is better):** model 0.1553 vs market 0.1570 on 1879 rounds -> model sharper
3. **Simulated profit after fees:** -135.99 on 99 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.66 to +0.91
4. **Quote available at simulated tap (size not verified):** 5s 153/307 · 10s 144/307 · 20s 130/307 · 30s 99/307
5. **Max drawdown:** -184.12
6. **Loop health and missing data:** 176 runs, stalls over 5s 20/290336 loops, longest BTC price gap 21.8s · checks with no market quote 219/9191 (book fallback used 3801) · bad close samples 41 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 99/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 99/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 183/307 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 99 tickets at every delay (right 41/99): 5s -154.02 · 10s -156.00 · 20s -148.82 · 30s -135.99. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 54, of which right 34/54. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1768 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1765 | 67.6% | 65.7% | +0.019 | -0.002 to +0.040 | $+333.14 | NO EDGE |
| Lean (bet the side BTC is on now) | 1768 | 67.8% | 67.9% | -0.001 | -0.023 to +0.020 | $-23.08 | NO EDGE |
| Edge (model beats the ask by 3c+) | 955 | 46.0% | 40.3% | +0.057 | +0.028 to +0.085 | $+539.69 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 423 | 62.9% | 51.6% | +0.113 | +0.067 to +0.159 | $+477.31 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2027 vs market 0.2079 -> **model is sharper**

## 3:30 left (1848 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1839 | 65.7% | 64.5% | +0.012 | -0.007 to +0.032 | $+223.25 | NO EDGE |
| Lean (bet the side BTC is on now) | 1845 | 72.2% | 72.2% | +0.001 | -0.019 to +0.020 | $+15.16 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1099 | 36.7% | 33.9% | +0.028 | +0.003 to +0.053 | $+309.02 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 202 | 55.0% | 50.6% | +0.044 | -0.023 to +0.111 | $+88.41 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1840 vs market 0.1845 -> **model is sharper**

## 3:00 left (1853 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1837 | 67.2% | 63.6% | +0.035 | +0.017 to +0.054 | $+650.74 | PASSES |
| Lean (bet the side BTC is on now) | 1839 | 76.2% | 75.4% | +0.008 | -0.010 to +0.027 | $+148.45 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1206 | 32.7% | 29.5% | +0.031 | +0.009 to +0.053 | $+378.66 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 99 | 86.9% | 71.9% | +0.150 | +0.082 to +0.217 | $+148.41 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1635 vs market 0.1652 -> **model is sharper**

## 2:00 left (1853 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1725 | 60.2% | 58.3% | +0.019 | +0.002 to +0.035 | $+319.73 | PASSES |
| Lean (bet the side BTC is on now) | 1684 | 81.8% | 80.4% | +0.015 | -0.003 to +0.032 | $+247.83 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1399 | 20.8% | 19.6% | +0.012 | -0.005 to +0.029 | $+163.65 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 50 | 88.0% | 72.5% | +0.155 | +0.064 to +0.247 | $+77.57 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1277 vs market 0.1261 -> **market is sharper**

## 1:00 left (1825 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1350 | 48.4% | 46.0% | +0.025 | +0.008 to +0.041 | $+333.57 | PASSES |
| Lean (bet the side BTC is on now) | 1107 | 85.1% | 81.5% | +0.036 | +0.016 to +0.056 | $+401.00 | PASSES |
| Edge (model beats the ask by 3c+) | 1631 | 14.0% | 11.4% | +0.027 | +0.014 to +0.039 | $+435.56 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0862 vs market 0.0901 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1927, bias $-0.02, sd $0.37 (set BASIS_SD near 0)
- spot at open: n=1926, bias $-5.63, sd $22.04 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2132 | 1079 | 55% | 56% |
| 60%-70% | 1977 | 1173 | 65% | 70% |
| 70%-80% | 1661 | 1098 | 75% | 81% |
| 80%-90% | 3366 | 1434 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1879 | 8967 | 0.1553 | 0.157 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1927 (1879 with decision logging, v16+)
- Markets with a signal: 690
- Alerts attempted: 313 · delivered: 307 · delivery failed: 6
- Simulated fills (quote available, size not verified): 99
- Expired alerts: 208 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 268 markets, would have won 174, +133.36 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 148 markets, would have won 112, +332.62 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 274/307 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1932 · valid comparisons: 1829
- Missing/untrusted: 41 sampling gaps (>6s hole or <20 samples), 62 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.83, typical gap $5.09, worst $23.86
- Coinbase would have named the wrong winner: 66/1829 (3.6%)
- Rounds settling within $10 of the target: 243, wrong winner 62 (26%)
- Rounds settling within $25 of the target: 609, wrong winner 66 (11%)
- Rounds settling within $50 of the target: 1045, wrong winner 66 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 307 (goal: 300)
- Simulated paper trades: 99 · no-trade (expired/unconfirmed): 208
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 41/99 = 41% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -135.99 at $10 a trade · max drawdown: -184.12

## Ticket speed (measured, not assumed)

- Tickets: 313
- Coinbase trade -> we received it: median 1022 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1563 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 153/307 | 154 | 0 | -31.94 |
| 10s | 144/307 | 163 | 0 | -67.05 |
| 20s | 130/307 | 177 | 0 | -62.22 |
| 30s | 99/307 | 208 | 0 | -135.99 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 176 · loops: 290336 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

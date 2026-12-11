# polybot report

Updated 2026-12-11 20:44 UTC | 21735 checkpoints logged | 20636 graded | 4417 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4369 settled rounds observed · 654 alerts (644 delivered) · **163 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 97/4177 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 382
2. **Model vs market accuracy (Brier, lower is better):** model 0.1537 vs market 0.1578 on 4369 rounds -> model sharper
3. **Simulated profit after fees:** -145.88 on 163 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.70 to +0.91
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 163 trades at the live 0.11 coefficient -159.90 · zero fee -57.21. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 286/644 · 10s 265/644 · 20s 226/644 · 30s 163/644
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 415 runs, stalls over 5s 39/684642 loops, longest BTC price gap 21.8s · checks with no market quote 988/21463 (book fallback used 8018) · bad close samples 88 · undelivered alerts 10 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 163/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 163/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 394/643 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 163 tickets at every delay (right 70/163): 5s -181.49 · 10s -189.28 · 20s -179.95 · 30s -145.88. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 123, of which right 86/123. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3899 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3859 | 65.9% | 65.4% | +0.004 | -0.010 to +0.019 | $+173.47 | NO EDGE |
| Lean (bet the side BTC is on now) | 3862 | 67.9% | 67.7% | +0.003 | -0.012 to +0.017 | $+101.01 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1962 | 45.1% | 38.1% | +0.069 | +0.050 to +0.089 | $+1362.18 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 775 | 63.4% | 50.6% | +0.128 | +0.095 to +0.161 | $+992.12 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2043 vs market 0.2111 -> **model is sharper**

## 3:30 left (4139 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4087 | 66.4% | 64.3% | +0.020 | +0.007 to +0.034 | $+836.11 | PASSES |
| Lean (bet the side BTC is on now) | 4093 | 72.8% | 71.7% | +0.011 | -0.003 to +0.024 | $+432.88 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2374 | 38.2% | 32.9% | +0.053 | +0.036 to +0.070 | $+1252.61 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 466 | 63.3% | 51.5% | +0.118 | +0.076 to +0.161 | $+551.30 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1830 vs market 0.1878 -> **model is sharper**

## 3:00 left (4187 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4114 | 66.9% | 63.5% | +0.033 | +0.021 to +0.046 | $+1370.86 | PASSES |
| Lean (bet the side BTC is on now) | 4118 | 76.0% | 75.3% | +0.007 | -0.005 to +0.020 | $+292.31 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2649 | 32.2% | 28.1% | +0.040 | +0.025 to +0.055 | $+1066.73 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 158 | 86.7% | 72.4% | +0.143 | +0.089 to +0.197 | $+226.49 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1647 vs market 0.1676 -> **model is sharper**

## 2:00 left (4226 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3908 | 61.8% | 59.4% | +0.024 | +0.013 to +0.035 | $+929.83 | PASSES |
| Lean (bet the side BTC is on now) | 3837 | 82.6% | 80.3% | +0.023 | +0.012 to +0.035 | $+901.49 | PASSES |
| Edge (model beats the ask by 3c+) | 3168 | 20.8% | 19.2% | +0.016 | +0.005 to +0.027 | $+511.21 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 104 | 90.4% | 73.0% | +0.174 | +0.117 to +0.232 | $+181.25 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1266 vs market 0.1263 -> **market is sharper**

## 1:00 left (4185 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3082 | 49.3% | 45.9% | +0.033 | +0.023 to +0.044 | $+1029.86 | PASSES |
| Lean (bet the side BTC is on now) | 2524 | 87.0% | 81.4% | +0.055 | +0.042 to +0.068 | $+1397.50 | PASSES |
| Edge (model beats the ask by 3c+) | 3692 | 14.5% | 11.7% | +0.028 | +0.020 to +0.036 | $+1046.39 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0797 vs market 0.0871 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4383, bias $-0.01, sd $0.25 (set BASIS_SD near 0)
- spot at open: n=4382, bias $-3.79, sd $35.30 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5053 | 2569 | 55% | 57% |
| 60%-70% | 4564 | 2764 | 65% | 71% |
| 70%-80% | 3692 | 2482 | 75% | 83% |
| 80%-90% | 7316 | 3305 | 87% | 97% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4369 | 20456 | 0.1537 | 0.1578 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4417 (4369 with decision logging, v16+)
- Markets with a signal: 1368
- Alerts attempted: 654 · delivered: 644 · delivery failed: 10
- Simulated fills (quote available, size not verified): 163
- Expired alerts: 481 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 538 markets, would have won 368, +499.09 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 247 markets, would have won 198, +686.40 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 24 markets, would have won 17, +21.89 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 597/644 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4559 · valid comparisons: 4177
- Missing/untrusted: 88 sampling gaps (>6s hole or <20 samples), 256 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.75, typical gap $7.92, worst $359.05
- Coinbase would have named the wrong winner: 97/4177 (2.3%)
- Rounds settling within $10 of the target: 426, wrong winner 91 (21%)
- Rounds settling within $25 of the target: 1066, wrong winner 97 (9%)
- Rounds settling within $50 of the target: 1910, wrong winner 97 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 643 (goal: 300)
- Simulated paper trades: 163 · no-trade (expired/unconfirmed): 480
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 70/163 = 43% vs break-even 44.9% (price paid + fee)
- Paper P&L after fees: -145.88 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 654
- Coinbase trade -> we received it: median 987 ms (worst 11434)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 286/643 | 357 | 0 | +321.22 |
| 10s | 265/643 | 378 | 0 | +270.00 |
| 20s | 226/643 | 417 | 0 | +86.89 |
| 30s | 163/643 | 480 | 0 | -145.88 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 415 · loops: 684642 · loops over 5s: 39 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

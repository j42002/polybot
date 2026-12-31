# polybot report

Updated 2026-12-31 10:42 UTC | 46892 checkpoints logged | 41358 graded | 9520 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9472 settled rounds observed · 1231 alerts (1196 delivered) · **309 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 183/9048 valid rounds (2.0%) where Coinbase points at the wrong winner · missing 928
2. **Model vs market accuracy (Brier, lower is better):** model 0.1531 vs market 0.1569 on 9472 rounds -> model sharper
3. **Simulated profit after fees:** -335.59 on 309 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.41 to +0.24
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 309 trades at the live 0.11 coefficient -361.86 · zero fee -169.46. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 619/1196 · 10s 541/1196 · 20s 415/1196 · 30s 309/1196
5. **Max drawdown:** -393.37
6. **Loop health and missing data:** 908 runs, stalls over 5s 96/1497920 loops, longest BTC price gap 1162.7s · checks with no market quote 5424/46620 (book fallback used 14919) · bad close samples 197 · undelivered alerts 35 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 309/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 309/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 729/1195 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 309 tickets at every delay (right 129/309): 5s -427.28 · 10s -435.72 · 20s -423.48 · 30s -335.59. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 310, of which right 208/310. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7336 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7288 | 66.1% | 65.3% | +0.008 | -0.003 to +0.018 | $+562.49 | NO EDGE |
| Lean (bet the side BTC is on now) | 7299 | 68.1% | 67.6% | +0.005 | -0.006 to +0.015 | $+342.73 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3588 | 45.1% | 38.6% | +0.065 | +0.051 to +0.080 | $+2341.14 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1424 | 64.2% | 50.7% | +0.134 | +0.110 to +0.159 | $+1915.27 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2034 vs market 0.2094 -> **model is sharper**

## 3:30 left (7845 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7781 | 65.7% | 64.2% | +0.015 | +0.005 to +0.025 | $+1165.51 | PASSES |
| Lean (bet the side BTC is on now) | 7796 | 72.5% | 71.7% | +0.008 | -0.002 to +0.018 | $+624.00 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4407 | 38.2% | 33.4% | +0.048 | +0.035 to +0.060 | $+2104.95 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 897 | 62.3% | 51.0% | +0.113 | +0.082 to +0.144 | $+1015.78 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1883 -> **model is sharper**

## 3:00 left (8087 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7987 | 65.9% | 63.5% | +0.024 | +0.015 to +0.033 | $+1929.24 | PASSES |
| Lean (bet the side BTC is on now) | 8001 | 75.7% | 74.9% | +0.008 | -0.001 to +0.017 | $+671.37 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4973 | 32.3% | 28.4% | +0.039 | +0.028 to +0.050 | $+1937.85 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 286 | 86.0% | 72.2% | +0.138 | +0.098 to +0.178 | $+395.13 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1683 -> **model is sharper**

## 2:00 left (9034 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8474 | 61.6% | 59.2% | +0.024 | +0.016 to +0.032 | $+2023.19 | PASSES |
| Lean (bet the side BTC is on now) | 8351 | 81.7% | 79.6% | +0.021 | +0.013 to +0.029 | $+1726.85 | PASSES |
| Edge (model beats the ask by 3c+) | 6738 | 22.5% | 20.1% | +0.025 | +0.017 to +0.033 | $+1664.26 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 268 | 90.7% | 72.1% | +0.186 | +0.151 to +0.221 | $+498.33 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1303 vs market 0.1311 -> **model is sharper**

## 1:00 left (9056 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6847 | 50.4% | 47.2% | +0.032 | +0.024 to +0.039 | $+2159.90 | PASSES |
| Lean (bet the side BTC is on now) | 5742 | 86.5% | 81.4% | +0.051 | +0.043 to +0.060 | $+2935.41 | PASSES |
| Edge (model beats the ask by 3c+) | 7973 | 14.7% | 11.9% | +0.028 | +0.022 to +0.034 | $+2221.70 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0841 vs market 0.0904 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9486, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9484, bias $-1.32, sd $31.28 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 10060 | 5193 | 55% | 57% |
| 60%-70% | 9110 | 5604 | 65% | 71% |
| 70%-80% | 7341 | 5066 | 75% | 83% |
| 80%-90% | 14836 | 6956 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9472 | 41178 | 0.1531 | 0.1569 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9520 (9472 with decision logging, v16+)
- Markets with a signal: 2635
- Alerts attempted: 1231 · delivered: 1196 · delivery failed: 35
- Simulated fills (quote available, size not verified): 309
- Expired alerts: 887 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1061 markets, would have won 740, +1082.04 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 453 markets, would have won 365, +1237.29 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1138/1196 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9976 · valid comparisons: 9048
- Missing/untrusted: 197 sampling gaps (>6s hole or <20 samples), 693 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.58, typical gap $14.28, worst $559.71
- Coinbase would have named the wrong winner: 183/9048 (2.0%)
- Rounds settling within $10 of the target: 1178, wrong winner 172 (15%)
- Rounds settling within $25 of the target: 2809, wrong winner 179 (6%)
- Rounds settling within $50 of the target: 4841, wrong winner 179 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1195 (goal: 300)
- Simulated paper trades: 309 · no-trade (expired/unconfirmed): 886
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 129/309 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -335.59 at $10 a trade · max drawdown: -393.37

## Ticket speed (measured, not assumed)

- Tickets: 1231
- Coinbase trade -> we received it: median 1005 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 614)
- Decision -> Discord accepted: median 1614 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 619/1195 | 576 | 0 | +668.11 |
| 10s | 541/1195 | 654 | 0 | +493.28 |
| 20s | 415/1195 | 780 | 0 | +13.68 |
| 30s | 309/1195 | 886 | 0 | -335.59 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 908 · loops: 1497920 · loops over 5s: 96 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

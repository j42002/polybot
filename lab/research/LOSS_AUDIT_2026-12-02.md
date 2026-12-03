# Loss Intelligence Audit: 5m paper test, v18+ frozen cohort

- **Input commit:** `7e18ddf` (main). Snapshot taken 2026-12-03 02:10 UTC report state.
- **Script:** `lab/research/loss_audit.py`. Numbers: `lab/research/loss_audit.json`. Check: `tests/test_loss_audit.py`.
- **Inputs:** committed `data/tickets.csv`, `data/results.csv`, `data/checkpoints.csv` and `data/closes.csv` only. No API calls.
- **Scope:** v18+ JJ tickets only. Legacy rows and the SAFE test (3 signals, separate) are excluded from every number.
- **Approval:** owner-approved on #12 (2026-12-02). Nothing here changes scoring, records, rules or running experiments.

## 0. Reconciliation with `data/report.md`

All counts reproduce `grade.py`'s own research section exactly:
- 328 alerts, 322 delivered, **104 simulated trades**, **−150.13** after fees.
- Quote available at the simulated tap: 162 / 153 / 137 / 104 at 5 / 10 / 20 / 30 s.

## 1. The picks are right more often than the price needs

- On all 322 delivered alerts, the side was right **59.6%** of the time.
- Average break-even at the alert price is **50.8%**.
- If every alert had been filled at its alert price, the total would be **+630.94**. That is a hypothetical upper bound, not an executable result.

**So the signal itself is not what loses money.**

## 2. Largest supported contributor: which alerts survive to the trade depends on the outcome

| Simulated tap | Quote available if the pick was **right** | if **wrong** | Right among available | P&L of available cohort |
|---|---|---|---|---|
| 5s | 42% | 62% | 50.0% | +5.56 |
| 10s | 39% | 60% | 49.0% | −29.66 |
| 20s | 34% | 55% | 48.2% | −55.39 |
| 30s (official) | **22%** | **47%** | **41.4%** | **−150.13** |

- At 30s a right call is less than half as likely to still be buyable as a wrong one. The 60% pick accuracy becomes a 41% win rate on the trades.
- From 5s to 30s, the ask on **right** calls rose by an average of **+5.7c**. On **wrong** calls it fell by **−1.2c**. The market moves toward the true outcome within seconds of the alert.
- 58 alerts were buyable at 5s and gone by 30s; **38 of those 58 were right**.
- Trades filled on average **3.1c below** the alert price. A cheaper fill here mostly means the market moved against the pick.
- **Same-ticket comparison:** the same 104 trades score −166.12 / −168.21 / −162.96 / −150.13 at 5 / 10 / 20 / 30 s. Within one fixed set of tickets, the delay hardly matters.

The loss comes from **which** tickets remain buyable, not from paying more for the same tickets.

This is a pattern in the records (correlation). It points to adverse selection through quote availability. Saved data can't prove the cause, and it can't show that a faster tap would have been filled.

## 3. P&L per trade and per signal

| | Value |
|---|---|
| Trades | 104 (43 wins, 41.3%) |
| Average fill / break-even at fill | 0.430 / 45.2% |
| Total / per trade | −150.13 / −1.44 (95% range −3.65 to +0.77, includes zero) |
| Per delivered signal (no trade = 0) | −0.47 |
| Average win / average loss | +11.51 / −10.58 |

### Fee sensitivity: same 104 trades, separate numbers, never merged

| Assumption | Total |
|---|---|
| 0.095 judged (official) | **−150.13** |
| 0.11 live coefficient | −159.03 |
| zero fee | −93.85 |
| 0.11 + 1c worse entry | −179.57 |

**Fees cost about $56 over 104 trades, but the cohort loses even at zero fee.** The fee is a secondary contributor.

## 4. Timing, missing data and settlement

- Decision → Discord send: median 1.56s, max 4.87s. BTC spot lag median 1.0s.
- Of 328 alerts, 218 EXPIRED (the price left the cap before 30s), 104 were tradeable and 6 were undelivered. Across all 248 recorded cap crossings, the median was 5s after send.
- 0 delivered alerts have no settled winner.
- Settlement: Coinbase points at the wrong winner in 75 of 2,009 valid rounds (3.7%), with 110 missing.
  - Grading uses the official `settlementPx`, so this affects the live signal input, not the score.
  - Which of those rounds were traded is **not identifiable**: the settlement-check records carry no market id.

## 5. Exploratory splits (small cells, descriptive only, never a filter)

| Chronological block | Trades | Wins | P&L | 95% per trade |
|---|---|---|---|---|
| 1 (Nov 25–28) | 26 | 12 | −20.88 | −5.17 to +3.56 |
| 2 (Nov 28–29) | 26 | 13 | +15.74 | −4.01 to +5.22 |
| 3 (Nov 29–30) | 26 | 8 | −84.51 | −7.80 to +1.30 |
| 4 (Nov 30–Dec 3) | 26 | 10 | −60.48 | −6.59 to +1.94 |

- **By fill price:**
  - <45c: 60 trades, 18 wins, −140.73
  - 45–55c: 23 trades, 12 wins, +4.33
  - 55–65c: 13 trades, 7 wins, −19.00
  - ≥65c: 8 trades, 6 wins, +5.27
- **By checkpoint:**
  - 4:00 left: 64 trades, 31 wins, +13.66
  - 3:30 left: 40 trades, 12 wins, −163.79

How to read these:
- Every block's interval includes zero.
- The <45c and 3:30 cells are consistent with the selection effect in §2: cheap fills are often the ones the market moved against.
- **No threshold or filter is proposed from these cells.** Picking the good-looking cell after the fact is exactly the overfitting the prereg forbids.

## What can't be identified from saved records

1. Whether any quote was **executable at $10**. Ask size is logged, but its units aren't verified, and no orders exist.
2. The real human **tap latency**: 30s is a paper assumption, not a measured delay.
3. Whether a faster tap would have been filled before the price moved: queue position and competing takers aren't recorded.
4. Which traded rounds had a Coinbase/official winner disagreement (no market id in the settlement-check records).
5. Causation. Everything above is descriptive.

## Measurement-only recommendations (priority order; no strategy change, no new filter)

1. **Log the order book at alert time and at each delay** (best 3 levels, both sides, with size units confirmed). This would show directly whether the vanishing quotes were thin top-of-book levels. Needs approval: it's a logging change to a frozen bot.
2. **Add the market id to the settlement-check records** (`closes.csv` pairs) so disagreement can be linked to trades. Reporting-only change in `grade.py`.
3. **Report "right among available" next to the win rate at every delay** in `data/report.md`, so the selection gap stays visible as the sample grows. Reporting only.
4. **Keep the SAFE +10s test separate.** Do not pick a delay from its first signals: so far 3 signals, 3 buyable at 5s, 0 at 10s.

## Verdict

**Not judged.** The 300-trade target hasn't been reached (104/300). The evidence supports one main explanation for the losses so far: correct calls are priced in faster than a 30-second simulated tap, so the trades that remain are skewed toward wrong calls. Fees add about $9 more at the live 0.11 coefficient. Neither finding is a reason to change the frozen experiment mid-run.

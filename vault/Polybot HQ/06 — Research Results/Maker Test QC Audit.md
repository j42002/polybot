---
polybot_auto: true
updated: 2026-12-02 17:07 UTC
tags: [results, experiment/maker15, audit]
---
# 🔍 Maker Test QC Audit

# maker15 QC audit (read-only)

Generated 2026-12-02 16:39 UTC from data/maker15/orders.csv. Does not change maker15.py, its rules or its data. Requested in ChatGPT's QC review (PR #9).

**Snapshot:** 226 posted orders, last order 2026-12-02 16:27 UTC. data/maker15/report.md is its own snapshot; compare the two only at the same order count.

## Integrity audit

- Orders re-checked: 226 · fetch errors: 0 · incomplete pagination: 0
- Duplicate trade IDs: 0 · wrong-ticker prints: 0 · block trades seen (excluded by the rule): 0 · unordered pages: 0
- **Fill status recomputed on deduplicated, complete trade lists: 226/226 match the recorded status**
- Marketable at post (a print below our limit in the 2 min before posting, so we might have been a taker): **42** · recorded ask more than 5c from the last print: 93
- Age of the last print before posting (s): median 0, max 0
- Series fee fields now: `{'fee_multiplier': 1, 'fee_type': 'quadratic'}`

### Quote staleness (discovered issue: design faithfulness, not fill correctness)

- The ask maker15 records comes from the `/markets` list. On 93/226 orders it was more than 5c from trades printing in the same second, so the posted limit was often not really 'ask minus 2c'. Fill grading stays valid for the limit actually posted (93/93 of these orders recompute to the same fill status), but the test is not cleanly testing its stated rule.
- Maker P&L on clean-quote orders: -43.00 (125 orders) · on flagged-quote orders: -72.55 (101)
- Marketable-at-post orders would really have executed at once as takers: a taker fee at the limit would cost 8.43 in total (and the price could only have been better). Not material to P&L.
- **Taker counterfactual at the last real print** (instead of the stale ask): -154.74 on 226 orders vs maker P&L in the headline below. The stale-ask taker line further down is kept for transparency but is not reliable.
- Proposed fix (read the ask from the order book at post time) was NOT approved: the maker test was stopped on 2026-12-02 (Jacob, on ChatGPT's QC verdict). Results are archived unchanged.

Per-order detail: data/maker15_audit/audit.csv.

## Headline numbers (unfilled orders count as $0, never as earned)

- Orders posted **226** · filled **147** · unfilled 79 · span 2026-11-26 14:27 to 2026-12-02 15:12 UTC (7 calendar days, 35 four-hour blocks)
- **P&L per posted order: -0.51** (total -115.55 over 226 posted). 95% range by day blocks: -1.40 to +0.23 · by 4-hour blocks: -1.19 to +0.19
- P&L per fill: -0.79 · if a 0.0175 maker fee applied: total -123.12
- Equal-weight: win 68.7% vs break-even 72.9% (-4.2 pts)
- **Contract-weighted: win 57.6% vs break-even 62.7% (-5.1 pts)** over 2260 contracts
- Worst single loss -10.00 · max drawdown -179.96

## Adverse selection (fill rate depends on the outcome)

- Signal right on 180/226 posted orders (80%).
- **Fill rate when our side WON: 101/180 (56%) · when it LOST: 46/46 (100%)**
- A resting buy fills when the price falls through it. Losers always fall, so they always fill; many winners never come back down.

## Same orders, as taker buys at the RECORDED ask (unreliable: that ask is often stale, see the audit above)

- Taker P&L on the same 226 posted signals: **-36.09** (-0.16 per order) vs maker -115.55
- Shows whether the cheaper price or the signal itself is doing the work. Exploratory, not part of the frozen rule.

## Splits (exploratory; small cells)

| Split | posted | filled | win of fills | P&L | P&L / posted |
|---|---|---|---|---|---|
| ask under 60c | 37 | 32 | 34% | -72.52 | -1.96 |
| ask 60-85c | 69 | 55 | 65% | -37.23 | -0.54 |
| ask 85c+ | 120 | 60 | 90% | -5.80 | -0.05 |
| 00-08 ET | 83 | 52 | 65% | -84.00 | -1.01 |
| 08-16 ET | 70 | 46 | 76% | +32.68 | +0.47 |
| 16-24 ET | 73 | 49 | 65% | -64.23 | -0.88 |
| day 2026-11-26 | 17 | 11 | 82% | +28.34 | +1.67 |
| day 2026-11-27 | 48 | 32 | 72% | +1.95 | +0.04 |
| day 2026-11-28 | 43 | 28 | 71% | -31.89 | -0.74 |
| day 2026-11-29 | 40 | 25 | 72% | -16.69 | -0.42 |
| day 2026-11-30 | 24 | 16 | 81% | +15.37 | +0.64 |
| day 2026-12-01 | 28 | 19 | 63% | -26.22 | -0.94 |
| day 2026-12-02 | 26 | 16 | 38% | -86.41 | -3.32 |

Small cells: these splits describe the sample, they are not findings. Nothing here changes the frozen rule.

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

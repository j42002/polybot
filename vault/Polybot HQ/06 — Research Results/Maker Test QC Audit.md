---
polybot_auto: true
updated: 2026-12-01 12:06 UTC
tags: [results, experiment/maker15, audit]
---
# 🔍 Maker Test QC Audit

# maker15 QC audit (read-only)

Generated 2026-12-01 07:14 UTC from data/maker15/orders.csv. Does not change maker15.py, its rules or its data. Requested in ChatGPT's QC review (PR #9).

## Integrity audit

- Orders re-checked: 178 · fetch errors: 0 · incomplete pagination: 0
- Duplicate trade IDs: 0 · wrong-ticker prints: 0 · block trades seen (excluded by the rule): 0 · unordered pages: 0
- **Fill status recomputed on deduplicated, complete trade lists: 178/178 match the recorded status**
- Marketable at post (a print below our limit in the 2 min before posting, so we might have been a taker): **31** · recorded ask more than 5c from the last print: 72
- Age of the last print before posting (s): median 0, max 0
- Series fee fields now: `{'fee_multiplier': 1, 'fee_type': 'quadratic'}`

### Quote staleness (discovered issue: design faithfulness, not fill correctness)

- The ask maker15 records comes from the `/markets` list. On 72/178 orders it was more than 5c from trades printing in the same second, so the posted limit was often not really 'ask minus 2c'. Fill grading stays valid for the limit actually posted (53/53 recomputed), but the test is not cleanly testing its stated rule.
- Maker P&L on clean-quote orders: +7.51 (100 orders) · on flagged-quote orders: -28.91 (78)
- Marketable-at-post orders would really have executed at once as takers: a taker fee at the limit would cost 5.62 in total (and the price could only have been better). Not material to P&L.
- **Taker counterfactual at the last real print** (instead of the stale ask): -44.54 on 178 orders vs maker P&L in the headline below. The stale-ask taker line further down is kept for transparency but is not reliable.
- Proposed fix (needs Jacob's approval, would start a separately labelled cohort): read the ask from the order book at post time. Not applied: the running cohort stays frozen.

Per-order detail: data/maker15_audit/audit.csv.

## Headline numbers (unfilled orders count as $0, never as earned)

- Orders posted **178** · filled **116** · unfilled 62 · span 2026-11-26 14:27 to 2026-12-01 03:57 UTC (6 calendar days, 27 four-hour blocks)
- **P&L per posted order: -0.12** (total -21.40 over 178 posted). 95% range by day blocks: -0.68 to +0.59 · by 4-hour blocks: -0.84 to +0.61
- P&L per fill: -0.18 · if a 0.0175 maker fee applied: total -26.93
- Equal-weight: win 73.3% vs break-even 75.2% (-1.9 pts)
- **Contract-weighted: win 68.4% vs break-even 69.8% (-1.3 pts)** over 1602 contracts
- Worst single loss -9.96 · max drawdown -100.89

## Adverse selection (fill rate depends on the outcome)

- Signal right on 147/178 posted orders (83%).
- **Fill rate when our side WON: 85/147 (58%) · when it LOST: 31/31 (100%)**
- A resting buy fills when the price falls through it. Losers always fall, so they always fill; many winners never come back down.

## Same orders, as taker buys at the RECORDED ask (unreliable: that ask is often stale, see the audit above)

- Taker P&L on the same 178 posted signals: **+43.56** (+0.24 per order) vs maker -21.40
- Shows whether the cheaper price or the signal itself is doing the work. Exploratory, not part of the frozen rule.

## Splits (exploratory; small cells)

| Split | posted | filled | win of fills | P&L | P&L / posted |
|---|---|---|---|---|---|
| ask under 60c | 24 | 20 | 40% | -12.06 | -0.50 |
| ask 60-85c | 58 | 46 | 65% | -26.72 | -0.46 |
| ask 85c+ | 96 | 50 | 94% | +17.38 | +0.18 |
| 00-08 ET | 59 | 36 | 78% | -1.66 | -0.03 |
| 08-16 ET | 57 | 37 | 78% | +28.04 | +0.49 |
| 16-24 ET | 62 | 43 | 65% | -47.78 | -0.77 |
| day 2026-11-26 | 17 | 11 | 82% | +28.34 | +1.67 |
| day 2026-11-27 | 48 | 32 | 72% | +1.95 | +0.04 |
| day 2026-11-28 | 43 | 28 | 71% | -31.89 | -0.74 |
| day 2026-11-29 | 40 | 25 | 72% | -16.69 | -0.42 |
| day 2026-11-30 | 24 | 16 | 81% | +15.37 | +0.64 |
| day 2026-12-01 | 6 | 4 | 50% | -18.48 | -3.08 |

Small cells: these splits describe the sample, they are not findings. Nothing here changes the frozen rule.

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

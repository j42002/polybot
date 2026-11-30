---
polybot_auto: true
updated: 2026-11-30 17:15 UTC
tags: [results, experiment/maker15, audit]
---
# 🔍 Maker Test QC Audit

# maker15 QC audit (read-only)

Generated 2026-11-30 16:24 UTC from data/maker15/orders.csv. Does not change maker15.py, its rules or its data. Requested in ChatGPT's QC review (PR #9).

## Integrity audit

- Orders re-checked: 169 · fetch errors: 0 · incomplete pagination: 0
- Duplicate trade IDs: 0 · wrong-ticker prints: 0 · block trades seen (excluded by the rule): 0 · unordered pages: 0
- **Fill status recomputed on deduplicated, complete trade lists: 169/169 match the recorded status**
- Marketable at post (a print below our limit in the 2 min before posting, so we might have been a taker): **27** · recorded ask more than 5c from the last print: 65
- Age of the last print before posting (s): median 0, max 0
- Series fee fields now: `{'fee_multiplier': 1, 'fee_type': 'quadratic'}`

### Quote staleness (discovered issue: design faithfulness, not fill correctness)

- The ask maker15 records comes from the `/markets` list. On 65/169 orders it was more than 5c from trades printing in the same second, so the posted limit was often not really 'ask minus 2c'. Fill grading stays valid for the limit actually posted (53/53 recomputed), but the test is not cleanly testing its stated rule.
- Maker P&L on clean-quote orders: +6.71 (98 orders) · on flagged-quote orders: -27.85 (71)
- Marketable-at-post orders would really have executed at once as takers: a taker fee at the limit would cost 4.83 in total (and the price could only have been better). Not material to P&L.
- **Taker counterfactual at the last real print** (instead of the stale ask): -47.92 on 169 orders vs maker P&L in the headline below. The stale-ask taker line further down is kept for transparency but is not reliable.
- Proposed fix (needs Jacob's approval, would start a separately labelled cohort): read the ask from the order book at post time. Not applied: the running cohort stays frozen.

Per-order detail: data/maker15_audit/audit.csv.

## Headline numbers (unfilled orders count as $0, never as earned)

- Orders posted **169** · filled **110** · unfilled 59 · span 2026-11-26 14:27 to 2026-11-30 14:57 UTC (5 calendar days, 25 four-hour blocks)
- **P&L per posted order: -0.13** (total -21.14 over 169 posted). 95% range by day blocks: -0.53 to +0.58 · by 4-hour blocks: -0.82 to +0.56
- P&L per fill: -0.19 · if a 0.0175 maker fee applied: total -26.37
- Equal-weight: win 73.6% vs break-even 75.1% (-1.5 pts)
- **Contract-weighted: win 68.4% vs break-even 69.8% (-1.4 pts)** over 1518 contracts
- Worst single loss -9.96 · max drawdown -100.89

## Adverse selection (fill rate depends on the outcome)

- Signal right on 140/169 posted orders (83%).
- **Fill rate when our side WON: 81/140 (58%) · when it LOST: 29/29 (100%)**
- A resting buy fills when the price falls through it. Losers always fall, so they always fill; many winners never come back down.

## Same orders, as taker buys at the RECORDED ask (unreliable: that ask is often stale, see the audit above)

- Taker P&L on the same 169 posted signals: **+39.81** (+0.24 per order) vs maker -21.14
- Shows whether the cheaper price or the signal itself is doing the work. Exploratory, not part of the frozen rule.

## Splits (exploratory; small cells)

| Split | posted | filled | win of fills | P&L | P&L / posted |
|---|---|---|---|---|---|
| ask under 60c | 23 | 19 | 37% | -26.22 | -1.14 |
| ask 60-85c | 53 | 43 | 67% | -11.00 | -0.21 |
| ask 85c+ | 93 | 48 | 94% | +16.08 | +0.17 |
| 00-08 ET | 59 | 36 | 78% | -1.66 | -0.03 |
| 08-16 ET | 54 | 35 | 77% | +9.82 | +0.18 |
| 16-24 ET | 56 | 39 | 67% | -29.30 | -0.52 |
| day 2026-11-26 | 17 | 11 | 82% | +28.34 | +1.67 |
| day 2026-11-27 | 48 | 32 | 72% | +1.95 | +0.04 |
| day 2026-11-28 | 43 | 28 | 71% | -31.89 | -0.74 |
| day 2026-11-29 | 40 | 25 | 72% | -16.69 | -0.42 |
| day 2026-11-30 | 21 | 14 | 79% | -2.85 | -0.14 |

Small cells: these splits describe the sample, they are not findings. Nothing here changes the frozen rule.

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*

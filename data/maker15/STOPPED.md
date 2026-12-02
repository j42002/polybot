# maker15: STOPPED 2026-12-02

Decision: Jacob, on ChatGPT's research-director QC verdict (2026-12-02). Claude agreed.

- Failed its pre-registered rule at the first 100 fills: win 74.0% vs break-even 75.3% (needed +3 points), P&L after fees -9.81.
- At the decision (report.md, 2026-12-02 16:34 UTC): 226 posted, 147 filled, win 68.7% vs break-even 72.9%, P&L after fees -115.55 at $10 per fill.
- Main cause is structural adverse selection: fill rate 100% when the side lost vs 58% when it won (audit snapshot, 205 orders). A resting buy fills when price falls through it.
- The order-book price fix proposed in the QC audit was NOT approved. No new cohort.
- The mirror15 same-moment quote log ran inside the same workflow and stopped with it (441 rows kept).

A run already in progress at merge time may add a few orders and finish the report; report.md holds the final numbers.

Archived unchanged: PREREG.md, orders.csv, report.md, maker15.py, data/maker15_audit/, data/mirror15/.
The workflow file .github/workflows/maker15.yml was removed; it is in git history if this is ever reopened.

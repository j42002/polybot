# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 324 · wins 135 (42%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -364.87 | -1.13 | -2.41 to +0.16 | 45.6% |
| B | observed live coefficient 0.11 (sensitivity) | -392.40 | -1.21 | -2.50 to +0.08 | 46.0% |
| C | zero fee (sensitivity) | -190.72 | -0.59 | -1.87 to +0.70 | 43.4% |
| D | observed 0.11 + 1c worse entry (stress) | -460.72 | -1.42 | -2.67 to -0.17 | 47.0% |

Check: line A reproduces the logged pnl10 total (-364.87): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

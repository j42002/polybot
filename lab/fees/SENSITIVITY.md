# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 233 · wins 99 (42%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -216.18 | -0.93 | -2.46 to +0.61 | 45.0% |
| B | observed live coefficient 0.11 (sensitivity) | -236.18 | -1.01 | -2.55 to +0.52 | 45.3% |
| C | zero fee (sensitivity) | -89.56 | -0.38 | -1.92 to +1.15 | 42.8% |
| D | observed 0.11 + 1c worse entry (stress) | -286.80 | -1.23 | -2.72 to +0.26 | 46.4% |

Check: line A reproduces the logged pnl10 total (-216.18): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 122 · wins 51 (42%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -163.64 | -1.34 | -3.39 to +0.70 | 45.4% |
| B | observed live coefficient 0.11 (sensitivity) | -174.04 | -1.43 | -3.47 to +0.62 | 45.7% |
| C | zero fee (sensitivity) | -97.83 | -0.80 | -2.84 to +1.24 | 43.2% |
| D | observed 0.11 + 1c worse entry (stress) | -198.42 | -1.63 | -3.62 to +0.37 | 46.7% |

Check: line A reproduces the logged pnl10 total (-163.64): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

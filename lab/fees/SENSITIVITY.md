# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 139 · wins 58 (42%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -163.20 | -1.17 | -3.13 to +0.78 | 45.0% |
| B | observed live coefficient 0.11 (sensitivity) | -175.14 | -1.26 | -3.22 to +0.70 | 45.3% |
| C | zero fee (sensitivity) | -87.65 | -0.63 | -2.59 to +1.32 | 42.8% |
| D | observed 0.11 + 1c worse entry (stress) | -204.13 | -1.47 | -3.38 to +0.44 | 46.3% |

Check: line A reproduces the logged pnl10 total (-163.20): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

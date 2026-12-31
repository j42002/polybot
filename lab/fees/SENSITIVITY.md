# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 309 · wins 129 (42%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -335.59 | -1.09 | -2.41 to +0.24 | 45.6% |
| B | observed live coefficient 0.11 (sensitivity) | -361.86 | -1.17 | -2.49 to +0.15 | 45.9% |
| C | zero fee (sensitivity) | -169.46 | -0.55 | -1.87 to +0.77 | 43.4% |
| D | observed 0.11 + 1c worse entry (stress) | -427.60 | -1.38 | -2.67 to -0.10 | 47.0% |

Check: line A reproduces the logged pnl10 total (-335.59): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

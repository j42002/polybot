# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 246 · wins 102 (41%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -294.81 | -1.20 | -2.68 to +0.28 | 45.2% |
| B | observed live coefficient 0.11 (sensitivity) | -315.87 | -1.28 | -2.76 to +0.20 | 45.5% |
| C | zero fee (sensitivity) | -161.52 | -0.66 | -2.13 to +0.82 | 43.0% |
| D | observed 0.11 + 1c worse entry (stress) | -367.47 | -1.49 | -2.93 to -0.05 | 46.5% |

Check: line A reproduces the logged pnl10 total (-294.81): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

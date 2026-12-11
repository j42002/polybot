# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 162 · wins 69 (43%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -164.66 | -1.02 | -2.82 to +0.79 | 45.0% |
| B | observed live coefficient 0.11 (sensitivity) | -178.59 | -1.10 | -2.91 to +0.70 | 45.3% |
| C | zero fee (sensitivity) | -76.62 | -0.47 | -2.27 to +1.33 | 42.8% |
| D | observed 0.11 + 1c worse entry (stress) | -212.63 | -1.31 | -3.07 to +0.45 | 46.3% |

Check: line A reproduces the logged pnl10 total (-164.66): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

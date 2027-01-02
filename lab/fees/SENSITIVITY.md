# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 331 · wins 140 (42%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -318.93 | -0.96 | -2.24 to +0.31 | 45.6% |
| B | observed live coefficient 0.11 (sensitivity) | -347.09 | -1.05 | -2.33 to +0.23 | 45.9% |
| C | zero fee (sensitivity) | -140.87 | -0.43 | -1.70 to +0.85 | 43.4% |
| D | observed 0.11 + 1c worse entry (stress) | -418.13 | -1.26 | -2.51 to -0.02 | 46.9% |

Check: line A reproduces the logged pnl10 total (-318.93): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

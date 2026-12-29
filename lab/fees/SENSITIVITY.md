# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 290 · wins 120 (41%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -329.49 | -1.14 | -2.51 to +0.24 | 45.5% |
| B | observed live coefficient 0.11 (sensitivity) | -354.21 | -1.22 | -2.59 to +0.15 | 45.8% |
| C | zero fee (sensitivity) | -173.21 | -0.60 | -1.97 to +0.77 | 43.3% |
| D | observed 0.11 + 1c worse entry (stress) | -415.92 | -1.43 | -2.77 to -0.10 | 46.8% |

Check: line A reproduces the logged pnl10 total (-329.49): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

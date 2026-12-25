# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 270 · wins 112 (41%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -308.52 | -1.14 | -2.56 to +0.28 | 45.5% |
| B | observed live coefficient 0.11 (sensitivity) | -331.50 | -1.23 | -2.65 to +0.19 | 45.9% |
| C | zero fee (sensitivity) | -163.15 | -0.60 | -2.02 to +0.81 | 43.3% |
| D | observed 0.11 + 1c worse entry (stress) | -388.73 | -1.44 | -2.82 to -0.06 | 46.9% |

Check: line A reproduces the logged pnl10 total (-308.52): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

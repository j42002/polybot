# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 185 · wins 83 (45%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -96.22 | -0.52 | -2.22 to +1.18 | 45.2% |
| B | observed live coefficient 0.11 (sensitivity) | -112.05 | -0.61 | -2.31 to +1.10 | 45.6% |
| C | zero fee (sensitivity) | +3.88 | +0.02 | -1.68 to +1.72 | 43.0% |
| D | observed 0.11 + 1c worse entry (stress) | -153.12 | -0.83 | -2.49 to +0.83 | 46.6% |

Check: line A reproduces the logged pnl10 total (-96.22): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 258 · wins 105 (41%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -342.30 | -1.33 | -2.77 to +0.12 | 45.2% |
| B | observed live coefficient 0.11 (sensitivity) | -364.39 | -1.41 | -2.86 to +0.03 | 45.6% |
| C | zero fee (sensitivity) | -202.64 | -0.79 | -2.23 to +0.66 | 43.0% |
| D | observed 0.11 + 1c worse entry (stress) | -417.97 | -1.62 | -3.03 to -0.21 | 46.6% |

Check: line A reproduces the logged pnl10 total (-342.30): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 201 · wins 89 (44%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -136.82 | -0.68 | -2.30 to +0.94 | 44.9% |
| B | observed live coefficient 0.11 (sensitivity) | -154.09 | -0.77 | -2.39 to +0.86 | 45.3% |
| C | zero fee (sensitivity) | -27.50 | -0.14 | -1.76 to +1.48 | 42.8% |
| D | observed 0.11 + 1c worse entry (stress) | -197.73 | -0.98 | -2.56 to +0.60 | 46.3% |

Check: line A reproduces the logged pnl10 total (-136.82): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

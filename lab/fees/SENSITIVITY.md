# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 107 · wins 44 (41%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -151.63 | -1.42 | -3.61 to +0.78 | 45.0% |
| B | observed live coefficient 0.11 (sensitivity) | -160.82 | -1.50 | -3.70 to +0.69 | 45.4% |
| C | zero fee (sensitivity) | -93.55 | -0.87 | -3.07 to +1.32 | 42.9% |
| D | observed 0.11 + 1c worse entry (stress) | -182.22 | -1.70 | -3.84 to +0.44 | 46.4% |

Check: line A reproduces the logged pnl10 total (-151.63): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

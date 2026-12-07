# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 126 · wins 52 (41%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -180.91 | -1.44 | -3.45 to +0.58 | 45.3% |
| B | observed live coefficient 0.11 (sensitivity) | -191.67 | -1.52 | -3.53 to +0.49 | 45.6% |
| C | zero fee (sensitivity) | -112.83 | -0.90 | -2.90 to +1.11 | 43.1% |
| D | observed 0.11 + 1c worse entry (stress) | -216.62 | -1.72 | -3.68 to +0.24 | 46.7% |

Check: line A reproduces the logged pnl10 total (-180.91): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

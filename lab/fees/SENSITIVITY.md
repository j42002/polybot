# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 196 · wins 87 (44%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -125.73 | -0.64 | -2.29 to +1.00 | 45.0% |
| B | observed live coefficient 0.11 (sensitivity) | -142.55 | -0.73 | -2.37 to +0.92 | 45.4% |
| C | zero fee (sensitivity) | -19.27 | -0.10 | -1.74 to +1.55 | 42.8% |
| D | observed 0.11 + 1c worse entry (stress) | -185.35 | -0.95 | -2.55 to +0.66 | 46.4% |

Check: line A reproduces the logged pnl10 total (-125.73): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

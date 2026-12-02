# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 100 · wins 42 (42%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -127.91 | -1.28 | -3.55 to +0.99 | 45.2% |
| B | observed live coefficient 0.11 (sensitivity) | -136.46 | -1.36 | -3.63 to +0.90 | 45.6% |
| C | zero fee (sensitivity) | -73.85 | -0.74 | -3.00 to +1.53 | 43.1% |
| D | observed 0.11 + 1c worse entry (stress) | -156.65 | -1.57 | -3.78 to +0.64 | 46.6% |

Check: line A reproduces the logged pnl10 total (-127.91): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

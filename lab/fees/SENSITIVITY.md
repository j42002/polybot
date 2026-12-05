# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 117 · wins 49 (42%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -157.26 | -1.34 | -3.43 to +0.74 | 45.3% |
| B | observed live coefficient 0.11 (sensitivity) | -167.26 | -1.43 | -3.51 to +0.65 | 45.6% |
| C | zero fee (sensitivity) | -94.01 | -0.80 | -2.88 to +1.27 | 43.1% |
| D | observed 0.11 + 1c worse entry (stress) | -190.53 | -1.63 | -3.66 to +0.40 | 46.6% |

Check: line A reproduces the logged pnl10 total (-157.26): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

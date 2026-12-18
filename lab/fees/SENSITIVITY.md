# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 213 · wins 92 (43%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -177.00 | -0.83 | -2.42 to +0.76 | 44.8% |
| B | observed live coefficient 0.11 (sensitivity) | -195.34 | -0.92 | -2.51 to +0.68 | 45.2% |
| C | zero fee (sensitivity) | -60.88 | -0.29 | -1.88 to +1.30 | 42.6% |
| D | observed 0.11 + 1c worse entry (stress) | -241.56 | -1.13 | -2.69 to +0.42 | 46.2% |

Check: line A reproduces the logged pnl10 total (-177.00): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 101 · wins 42 (42%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -138.56 | -1.37 | -3.62 to +0.88 | 45.1% |
| B | observed live coefficient 0.11 (sensitivity) | -147.21 | -1.46 | -3.71 to +0.80 | 45.5% |
| C | zero fee (sensitivity) | -83.85 | -0.83 | -3.08 to +1.42 | 43.0% |
| D | observed 0.11 + 1c worse entry (stress) | -167.39 | -1.66 | -3.85 to +0.54 | 46.5% |

Check: line A reproduces the logged pnl10 total (-138.56): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

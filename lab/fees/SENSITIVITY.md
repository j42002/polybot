# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 94 · wins 40 (43%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -109.39 | -1.16 | -3.51 to +1.18 | 45.4% |
| B | observed live coefficient 0.11 (sensitivity) | -117.40 | -1.25 | -3.60 to +1.10 | 45.7% |
| C | zero fee (sensitivity) | -58.69 | -0.62 | -2.97 to +1.72 | 43.2% |
| D | observed 0.11 + 1c worse entry (stress) | -136.65 | -1.45 | -3.74 to +0.83 | 46.7% |

Check: line A reproduces the logged pnl10 total (-109.39): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

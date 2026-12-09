# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 146 · wins 61 (42%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -167.23 | -1.15 | -3.06 to +0.77 | 45.0% |
| B | observed live coefficient 0.11 (sensitivity) | -179.78 | -1.23 | -3.14 to +0.68 | 45.3% |
| C | zero fee (sensitivity) | -87.88 | -0.60 | -2.51 to +1.31 | 42.8% |
| D | observed 0.11 + 1c worse entry (stress) | -210.36 | -1.44 | -3.30 to +0.42 | 46.3% |

Check: line A reproduces the logged pnl10 total (-167.23): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

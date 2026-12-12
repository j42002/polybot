# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 174 · wins 75 (43%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -156.12 | -0.90 | -2.64 to +0.84 | 45.0% |
| B | observed live coefficient 0.11 (sensitivity) | -171.06 | -0.98 | -2.72 to +0.76 | 45.4% |
| C | zero fee (sensitivity) | -61.65 | -0.35 | -2.09 to +1.38 | 42.9% |
| D | observed 0.11 + 1c worse entry (stress) | -208.06 | -1.20 | -2.89 to +0.50 | 46.4% |

Check: line A reproduces the logged pnl10 total (-156.12): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 286 · wins 119 (42%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -308.82 | -1.08 | -2.46 to +0.30 | 45.6% |
| B | observed live coefficient 0.11 (sensitivity) | -333.16 | -1.16 | -2.55 to +0.22 | 45.9% |
| C | zero fee (sensitivity) | -154.95 | -0.54 | -1.92 to +0.84 | 43.4% |
| D | observed 0.11 + 1c worse entry (stress) | -394.44 | -1.38 | -2.73 to -0.03 | 46.9% |

Check: line A reproduces the logged pnl10 total (-308.82): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

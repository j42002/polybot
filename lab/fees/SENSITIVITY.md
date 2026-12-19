# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 217 · wins 93 (43%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -194.41 | -0.90 | -2.47 to +0.68 | 44.7% |
| B | observed live coefficient 0.11 (sensitivity) | -213.13 | -0.98 | -2.56 to +0.59 | 45.0% |
| C | zero fee (sensitivity) | -75.88 | -0.35 | -1.92 to +1.22 | 42.5% |
| D | observed 0.11 + 1c worse entry (stress) | -259.92 | -1.20 | -2.73 to +0.34 | 46.1% |

Check: line A reproduces the logged pnl10 total (-194.41): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

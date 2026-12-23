# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 251 · wins 103 (41%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -314.39 | -1.25 | -2.72 to +0.22 | 45.1% |
| B | observed live coefficient 0.11 (sensitivity) | -335.92 | -1.34 | -2.81 to +0.13 | 45.4% |
| C | zero fee (sensitivity) | -178.19 | -0.71 | -2.18 to +0.76 | 42.9% |
| D | observed 0.11 + 1c worse entry (stress) | -388.54 | -1.55 | -2.98 to -0.12 | 46.4% |

Check: line A reproduces the logged pnl10 total (-314.39): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

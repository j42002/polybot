# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 209 · wins 92 (44%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -134.93 | -0.65 | -2.26 to +0.97 | 44.8% |
| B | observed live coefficient 0.11 (sensitivity) | -152.94 | -0.73 | -2.34 to +0.88 | 45.1% |
| C | zero fee (sensitivity) | -20.88 | -0.10 | -1.71 to +1.51 | 42.6% |
| D | observed 0.11 + 1c worse entry (stress) | -199.21 | -0.95 | -2.52 to +0.62 | 46.1% |

Check: line A reproduces the logged pnl10 total (-134.93): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

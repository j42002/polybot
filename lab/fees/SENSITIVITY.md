# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 89 · wins 38 (43%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -109.40 | -1.23 | -3.62 to +1.16 | 46.0% |
| B | observed live coefficient 0.11 (sensitivity) | -116.91 | -1.31 | -3.70 to +1.08 | 46.3% |
| C | zero fee (sensitivity) | -61.91 | -0.70 | -3.08 to +1.69 | 43.8% |
| D | observed 0.11 + 1c worse entry (stress) | -134.82 | -1.51 | -3.85 to +0.82 | 47.3% |

Check: line A reproduces the logged pnl10 total (-109.40): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

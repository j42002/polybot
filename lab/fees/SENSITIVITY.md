# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 282 · wins 118 (42%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -290.09 | -1.03 | -2.42 to +0.37 | 45.7% |
| B | observed live coefficient 0.11 (sensitivity) | -314.02 | -1.11 | -2.51 to +0.28 | 46.1% |
| C | zero fee (sensitivity) | -138.76 | -0.49 | -1.89 to +0.90 | 43.5% |
| D | observed 0.11 + 1c worse entry (stress) | -374.79 | -1.33 | -2.69 to +0.03 | 47.1% |

Check: line A reproduces the logged pnl10 total (-290.09): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

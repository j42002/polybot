# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 227 · wins 96 (42%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -213.98 | -0.94 | -2.50 to +0.61 | 44.7% |
| B | observed live coefficient 0.11 (sensitivity) | -233.57 | -1.03 | -2.59 to +0.53 | 45.0% |
| C | zero fee (sensitivity) | -89.94 | -0.40 | -1.95 to +1.16 | 42.5% |
| D | observed 0.11 + 1c worse entry (stress) | -282.92 | -1.25 | -2.76 to +0.27 | 46.0% |

Check: line A reproduces the logged pnl10 total (-213.98): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

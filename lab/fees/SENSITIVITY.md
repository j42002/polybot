# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 274 · wins 115 (42%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -290.08 | -1.06 | -2.46 to +0.35 | 45.7% |
| B | observed live coefficient 0.11 (sensitivity) | -313.33 | -1.14 | -2.55 to +0.26 | 46.1% |
| C | zero fee (sensitivity) | -143.05 | -0.52 | -1.93 to +0.88 | 43.5% |
| D | observed 0.11 + 1c worse entry (stress) | -371.73 | -1.36 | -2.73 to +0.01 | 47.1% |

Check: line A reproduces the logged pnl10 total (-290.08): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

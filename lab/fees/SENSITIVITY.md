# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 301 · wins 126 (42%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -319.30 | -1.06 | -2.40 to +0.28 | 45.7% |
| B | observed live coefficient 0.11 (sensitivity) | -344.84 | -1.15 | -2.49 to +0.20 | 46.0% |
| C | zero fee (sensitivity) | -157.73 | -0.52 | -1.87 to +0.82 | 43.5% |
| D | observed 0.11 + 1c worse entry (stress) | -409.13 | -1.36 | -2.67 to -0.05 | 47.0% |

Check: line A reproduces the logged pnl10 total (-319.30): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

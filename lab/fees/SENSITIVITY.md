# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 192 · wins 85 (44%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -126.18 | -0.66 | -2.32 to +1.01 | 45.0% |
| B | observed live coefficient 0.11 (sensitivity) | -142.66 | -0.74 | -2.41 to +0.92 | 45.4% |
| C | zero fee (sensitivity) | -21.90 | -0.11 | -1.78 to +1.55 | 42.8% |
| D | observed 0.11 + 1c worse entry (stress) | -184.62 | -0.96 | -2.58 to +0.66 | 46.4% |

Check: line A reproduces the logged pnl10 total (-126.18): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

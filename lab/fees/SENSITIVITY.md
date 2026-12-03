# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 104 · wins 43 (41%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -150.13 | -1.44 | -3.65 to +0.77 | 45.2% |
| B | observed live coefficient 0.11 (sensitivity) | -159.03 | -1.53 | -3.74 to +0.68 | 45.5% |
| C | zero fee (sensitivity) | -93.85 | -0.90 | -3.11 to +1.30 | 43.0% |
| D | observed 0.11 + 1c worse entry (stress) | -179.57 | -1.73 | -3.88 to +0.43 | 46.5% |

Check: line A reproduces the logged pnl10 total (-150.13): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

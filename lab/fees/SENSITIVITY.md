# Fee sensitivity: 5m paper cohort (v18+)

Reporting only. The judged result is line A and is unchanged. B-D are separate what-ifs, never merged.

Trades: 155 · wins 65 (42%)

| | Assumption | Total ($10 each) | Per trade | 95% range per trade | Break-even win rate |
|---|---|---|---|---|---|
| A | judged coefficient 0.095 (official) | -179.11 | -1.16 | -3.00 to +0.69 | 44.9% |
| B | observed live coefficient 0.11 (sensitivity) | -192.44 | -1.24 | -3.09 to +0.60 | 45.3% |
| C | zero fee (sensitivity) | -94.83 | -0.61 | -2.45 to +1.23 | 42.8% |
| D | observed 0.11 + 1c worse entry (stress) | -224.64 | -1.45 | -3.25 to +0.35 | 46.3% |

Check: line A reproduces the logged pnl10 total (-179.11): YES.
Caveat: the live 0.11 was first read on 2026-11-28; the coefficient in force on earlier trade dates is not known.

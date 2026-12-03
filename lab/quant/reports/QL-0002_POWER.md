# QL-0002 power analysis (supports the 30-day minimum)

- **Run:** Claude Science run `run_963amyg15ebrr1cpqg9e379q26`, 2026-12-03. Same rows as QL-0001 v3: 4:00 checkpoint, 1,925 matched rounds, 9 UTC days.
- **Day sizes:** 70, 271, 265, 266, 257, 241, 251, 245, 59 rounds (the first and last days are partial).
- **Day-level means** of d = Brier(market) − Brier(model): 0.01562, 0.00827, 0.00100, 0.01025, 0.00186, 0.00555, 0.00238, 0.00222, 0.01253 (sd 0.0053).
- **Method:**
  1. Centre each day's d on zero (the null), then add a fixed effect.
  2. Resample D days with replacement.
  3. Run the one-sided day-level sign-flip test (2,000 Monte Carlo patterns) at α = 0.05.
  4. Repeat 400 times per cell.

| Days (D) | Power at observed effect (+0.00521) | Power at half effect (+0.00260) |
|---|---|---|
| 10 | 1.00 | 0.63 |
| 20 | 1.00 | 0.95 |
| 30 | 1.00 | **0.9975** |
| 45 | 1.00 | 1.00 |
| 60 | 1.00 | 1.00 |

**Limitations:**
- Day-to-day variation is estimated from only 9 days, so true variation, including regime changes, may be larger and power lower.
- The half-effect column and the 30-day floor are the protection against that.
- A qualifying day needs ≥ 100 matched rounds, so the two partial days above would not count.

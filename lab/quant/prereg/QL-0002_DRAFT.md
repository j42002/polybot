# QL-0002 preregistration: DRAFT (not approved; no data may be analysed under it)

**Status: DRAFT, awaiting ChatGPT QC and Jacob's approval.**

When approved, this file is copied to `QL-0002.md` with three added lines: the approval status, who approved it, and the UTC approval time. Their exact wording is what `registry.prereg_failures` checks. Its sha256 is recorded in the experiment record. Any later edit invalidates it.

## 1. Question

Does the frozen 5m model's probability of Up forecast the official winner better than the market's own mid price, **4:00 before the round ends**, on rounds that nobody has seen yet?

## 2. Why this is confirmatory

QL-0001 (exploratory; records v1, v2 and v3 kept) found, on 1,925 matched rounds over 9 days:
- an advantage at 4:00 left: Brier difference +0.0052, 95% range +0.0030 to +0.0081, sign-flip p 0.00195 (the smallest possible with 9 days), 4 of 4 stability blocks;
- no advantage at 3:30.

The team has seen those data. Only new rounds can confirm the 4:00 finding.

## 3. Data (existing logging only: no new collection, no schedule, no code change to the bot)

- **Source:** `data/checkpoints.csv` (written by the frozen 5m bot) and `data/results.csv` (official `settlementPx` winner).
- **Window:** rounds whose `t_start` is at or after **00:00 UTC of the day after approval** (`FREEZE_TS`), until the stopping rule.
- **Rows:** frozen model `rw-m1.4-c0.88-b15` only; `quote_src` in clob, us_bbo or us_book; valid model_up, up_bid and up_ask; official winner present; one row per (round, checkpoint).
  - Primary uses the 4:00 row. Secondary uses the 3:30 row, on rounds with valid rows at **both** checkpoints.
  - If the frozen model is replaced, its rows are excluded, and the run stops if fewer than 30 days qualify.
- **Exclusions:** counted per checkpoint and per day (`excluded_share`). If more than 20% of rows are excluded over the whole window, the run is flagged INCOMPLETE and cannot conclude.
- **Timestamps:** each row's recorded `logged_utc` must be before the round end and within 30s of the nominal checkpoint. Any failure is listed, and the integrity check fails.

## 4. Stopping rule and sample size

- **Unit of independence:** one UTC day. A day **qualifies** with at least 100 matched rounds.
- **Stop:** when 30 qualifying days are collected. No looks before then, and no early stop for a good or bad result.
- **Power (lab/quant/reports/QL-0002_POWER.md):** resampling QL-0001's 9 days (null-centred, plus an effect), the one-sided sign-flip test at α = 0.05 has:
  - at the QL-0001 effect (+0.0052): ≈100% power at 10, 20 and 30 days;
  - at **half** that effect (+0.0026, allowing for exploratory over-estimation): 63% at 10 days, 95% at 20, **99.75% at 30**.
  - 30 days is chosen. Caveat: 9 days may understate day-to-day variation (regime change). The 30-day minimum is the protection against that.

## 5. Method (frozen; code `lab/quant/research/ql0002_confirmatory.py`, hash recorded at approval)

- **Score:** Brier(P(Up), winner) for model and market mid. d = Brier(market) − Brier(model) per round (d > 0 favours the model).
- **Primary test (one hypothesis, no multiplicity):** H1 is mean d > 0 at 4:00. One-sided day-level sign-flip randomization test (200,000 Monte Carlo sign patterns, seed 20261203), α = 0.05.
- **Interval:** day-block percentile bootstrap (5,000 resamples, seed 20261203).
- **Stability:** 4 chronological stability blocks (5 blocks, first unscored). The model is frozen, so nothing is trained.
- **Secondary (reported, not used for the verdict):** the same at 3:30, BH-adjusted with the primary.

## 6. Verdict rule (decided now)

| Result at 4:00 | Verdict |
|---|---|
| sign-flip p < 0.05 **and** bootstrap 95% lower bound > 0 **and** ≥ 3 of 4 stability blocks > 0 **and** integrity checks pass | **REPLICATED IN SIMULATION** (forecast advantage only) |
| bootstrap 95% upper bound < 0 | **REFUTED** |
| anything else, or INCOMPLETE | **INCONCLUSIVE** |

**No verdict permits trading or changes any strategy.** A forecast advantage is not a tradable edge: the loss audit shows right calls stop being buyable within seconds. Any trading question needs its own preregistered profitability study with executable prices and fees.

## 7. What would make this test invalid

- Any edit to this file or the code after approval.
- Looking at the outcome before 30 qualifying days.
- Changing the row rules, test or verdict rule after seeing data.
- Using rounds before `FREEZE_TS`.

## 8. Owner decision

Jacob approves or rejects this draft. Approval adds no data collection, schedule, credential or cost: it only lets the lab analyse rows the bot already writes, after the freeze date. The earliest result is about 30 days after approval.

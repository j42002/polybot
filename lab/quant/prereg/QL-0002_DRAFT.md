# QL-0002 preregistration: DRAFT (not approved; no data may be analysed under it)

**Status: DRAFT, awaiting ChatGPT QC and Jacob's approval.**

**Approval procedure (checked by `registry.prereg_failures` and `verify_approval_commit`):**
1. Jacob confirms directly, in chat or in person; a GitHub comment alone does not count.
2. Claude copies this text to the canonical path `lab/quant/prereg/QL-0002.md`. The copy adds three lines: an approval status line, an approver line naming Jacob, and the UTC approval time.
3. That file is committed in **one** commit whose message carries the trailers `Owner-Approved-By: Jacob` and `Owner-Confirmation: <where/when Jacob confirmed>`.
4. The same reviewed commit sets `CONFIG` in `ql0002_confirmatory.py`: path, sha256, and freeze date = 00:00 UTC of the next day.
5. The approval commit also **pins the analysis**: every file in `registry.ANALYSIS_FILES` (runner, scoring, adapter, integrity, registry, sandbox, launcher, vendored statistics, `requirements.txt`) at that commit must equal the code that runs, and the installed numpy/pandas/scipy must equal its pins.
6. The study must be started with `python lab/quant/run_study.py QL-0002`.
7. Any later commit touching the prereg file, any edit, any change to a pinned file, a version mismatch, or an approval time after the first data invalidates it.

**Residual gap:** the trailer attests Jacob's approval but does not prove it cryptographically. Signed commits would close that gap; that is an owner decision.

## 1. Question

Does the frozen 5m model's probability of Up forecast the official winner better than the market's own mid price, **4:00 before the round ends**, on rounds that nobody has seen yet?

## 2. Why this is confirmatory

QL-0001 (exploratory; records v1, v2 and v3 kept) found, on 1,925 matched rounds over 9 days:
- an advantage at 4:00 left: Brier difference +0.0052, 95% range +0.0030 to +0.0081, sign-flip p 0.00195 (the smallest possible with 9 days), 4 of 4 stability blocks;
- no advantage at 3:30.

The team has seen those data. Only new rounds can confirm the 4:00 finding.

## 3. Data (existing logging only: no new collection, no schedule, no code change to the bot)

- **Source:** `data/checkpoints.csv` (written by the frozen 5m bot) and `data/results.csv` (official `settlementPx` winner).
- **Window:** rounds with `FREEZE_TS ≤ t_start < FREEZE_TS + 60 days`. `FREEZE_TS` = 00:00 UTC of the day after approval. **The maximum observation window is 60 calendar days.**
- **Rows:** frozen model `rw-m1.4-c0.88-b15` only; `quote_src` in clob, us_bbo or us_book; valid model_up, up_bid and up_ask; official winner present; one row per (round, checkpoint).
  - **Primary sample: ALL valid 4:00 rows** in the window, not only rounds matched with 3:30.
  - Secondary (reported only): the 3:30 row on rounds that also have a valid 4:00 row, within the sample days.
  - If the frozen model is replaced, its rows are excluded, and the run stops if fewer than 30 days qualify.
- **Exclusions:** counted per checkpoint within the window (`excluded_share`). If more than 20% of 4:00 rows are excluded over the window, the run is flagged INCOMPLETE and cannot conclude.
- **Timestamps:** each row's recorded `logged_utc` must be before the round end and within 30s of the nominal checkpoint **on either side** (LOOKAHEAD, LATE_FEATURES and EARLY_FEATURES are all failures).
  - `logged_utc` is the time the row was recorded, which is an upper bound on when its inputs were read. It rules out look-ahead.
  - It does not prove when each input was read. That is a limitation; the bot doesn't log per-input times.

## 4. Stopping rule and sample size

- **Unit of independence:** one UTC day. A day **qualifies** with at least 100 valid 4:00 rows.
- **Stop:** the sample is the first 30 qualifying days in time order; later days are never used. No looks before then, and no early stop for a good or bad result.
- If 30 qualifying days are not reached within the 60-day window, the result is INCOMPLETE and the verdict is INCONCLUSIVE.
- **No interim look:** a day counts only after it has ended. Before the 30th qualifying day, the runner reports only collection progress (qualifying-day counts) and writes no record; no outcome or score is computed. An expired window gives an INCOMPLETE record with no performance figures.
- **Frozen denominator:** STOP_TS is the end of the 30th qualifying day. The analysis rows and the exclusion share are read only from [FREEZE_TS, STOP_TS); later rounds can never affect the verdict.
- **Power (lab/quant/reports/QL-0002_POWER.md):** resampling QL-0001's 9 days (null-centred, plus an effect), the one-sided sign-flip test at α = 0.05 has:
  - at the QL-0001 effect (+0.0052): ≈100% power at 10, 20 and 30 days;
  - at **half** that effect (+0.0026, allowing for exploratory over-estimation): 63% at 10 days, 95% at 20, **99.75% at 30**.
  - 30 days is chosen. Caveat: 9 days may understate day-to-day variation (regime change). The 30-day minimum is the protection against that.

## 5. Method (frozen; code `lab/quant/research/ql0002_confirmatory.py`, implemented and tested on synthetic data, hash pinned in `security/TRUSTED_CODE.json` at approval)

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

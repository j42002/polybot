# ChatGPT QC packet, round 2: Polybot Quant Lab (PR #17)

- **Branch:** `quant-lab`. Round 1 was reviewed at `82f8f83`; round 2 commits follow it.
- **Status:** not merged. PAPER_ONLY, $0, no new collection, schedule, credentials or live execution, and no frozen-strategy change.
- **Records:** QL-0001 v1 and v2 are preserved unchanged. v3 is the corrected analysis.

## Your 11 requested changes

| # | Request | Done | Evidence |
|---|---|---|---|
| 1 | Correct bootstrap significance | Primary p is now an **exact one-sided day-level sign-flip randomization test** (null-based; 2^9 = 512 patterns). A null-centred bootstrap p is reported as secondary. The uncentred tail is gone. | `ql0001_calibration.sign_flip_p`; `test_sign_flip_test_is_exact_and_null_based` |
| 2 | Matched market IDs | Both checkpoints use only the 1,925 rounds valid at both (4:00 had 1,948 available, 3:30 had 2,028) | `results.matching` in v3; `test_v3_record_matches_rounds_and_reports_exclusions` |
| 3 | Per-checkpoint exclusions | 4:00: 191 of 2,139 excluded (8.9%: 136 bad quote, 54 not frozen model, 1 no winner). 3:30: 112 of 2,140 (5.2%: 54 bad quote, 55 not frozen model, 3 missing value) | `results.exclusions.by_checkpoint` |
| 4 | Non-circular timestamps | Evidence is each row's **recorded `logged_utc`**. It must be before the round end (else LOOKAHEAD) and within 30s of the nominal checkpoint (else LATE_FEATURES). Missing timestamps are UNVERIFIED and count as a failure. v3: 0 failures. | `integrity.timestamps`; `test_leakage_is_detectable_and_missing_timestamps_fail` |
| 5 | Describe folds accurately | Renamed "chronological stability blocks of a frozen model (nothing trained)" in code, record and docs | `stability_note` in v3 |
| 6 | Isolation or trusted-only | Chose **trusted-only + credential-free**, documented as a guard, not OS isolation. The sandbox refuses entry unless every `.py` under `lab/quant` matches `security/TRUSTED_CODE.json`, and it removes secret-looking environment variables for the duration. A container with no network or credentials is the stated next step before any unreviewed code runs. | `test_trusted_code_manifest_is_current_and_enforced`, `test_sandbox_runs_credential_free` |
| 7 | Narrow the wallet-scanner exemption | The whole-file exemption is removed. Only the block between `# BEGIN DENY-LIST` and `# END DENY-LIST` is skipped; the rest of `sandbox.py` is scanned. | `tests/test_safety.py` |
| 8 | No silent skips | `importorskip` replaced by hard imports. CI installs `lab/quant/requirements.txt` in team-checks, on this branch. | `.github/workflows/team-checks.yml` line 28 |
| 9 | Exact pins + upstream hashes | Full suite run in a clean venv: **Python 3.12.3, numpy 2.4.6, pandas 2.3.3, scipy 1.17.1**, requests 2.32.3, pillow 12.0.0, pytest 9.0.1 → **75 passed**. Upstream re-verified from a fresh clone: `git show 7ee39fc:agent/src/quantlib/{multipletesting,crossvalidation}.py \| sha256sum` = `49967ce6…` / `5634f04e…`, identical to the vendored files. | QC run log below |
| 10 | Prereg and evidence validation | `registry.prereg_failures`: the file must be under `lab/quant/prereg/`, match the recorded sha256, state its approval status and approver (Jacob) and a UTC approval time, and that approval must precede the first data used. Integrity checks now need recorded evidence (adjusted p-values, stability results, baseline score, block count), not flags. | `test_replication_needs_a_real_approved_prereg_before_the_data`, `test_profitable_looking_invalid_result_is_rejected` |
| 11 | QL-0002 draft | `lab/quant/prereg/QL-0002_DRAFT.md`: 30 qualifying UTC days (≥ 100 matched rounds each), primary 4:00 only, exact verdict rule, 20% exclusion ceiling. Power is in `reports/QL-0002_POWER.md`. `ql0002_confirmatory.py` refuses to run until approved. | `test_ql0002_refuses_to_run_until_approved` |

## QL-0001 v3 (exploratory; verdict unchanged: INCONCLUSIVE)

| Checkpoint | Matched n | Brier model | Brier market mid | Diff (95% block bootstrap) | Sign-flip p | BH p | Stability blocks |
|---|---|---|---|---|---|---|---|
| 4:00 | 1,925 | 0.20286 | 0.20807 | +0.0052 (+0.0030 to +0.0081) | 0.00195 | 0.0039 | 4 of 4 |
| 3:30 | 1,925 | 0.18419 | 0.18530 | +0.0011 (−0.0030 to +0.0054) | 0.318 | 0.318 | 2 of 4 |

The 4:00 p-value is the **floor** of an exact test with 9 days (1/512). That is another reason 9 days cannot confirm anything.

## Power behind the 30-day minimum (QL-0002)

Resampling the 9 null-centred days, one-sided sign-flip test at α = 0.05:
- at the observed effect: power ≈1.00 at 10, 20 and 30 days;
- at half the effect: 0.63 at 10 days, 0.95 at 20, **0.9975 at 30**.

Caveat: 9 days may understate day-to-day variance.

## Mutation checks (each bug planted, manifest rebuilt so only the target test can fail)

- Credential scrub removed → `test_sandbox_runs_credential_free` fails (the other 74 pass).
- A wallet-library name added outside the deny-list block → `test_no_wallet_or_private_key_handling…` fails.
- Prereg date check disabled → `test_replication_needs_a_real_approved_prereg…` fails.
- An unreviewed edit to lab code → the trusted-manifest test fails.
- From round 1, still in place: DNS unblocked, ccxt allowed and verdict cap removed each fail their test.

## Decisions for Jacob (after your QC)

1. Merge PR #17.
2. Approve QL-0002. It uses existing logging only, analyses rounds after a freeze date, and gives its earliest result about 30 days later.

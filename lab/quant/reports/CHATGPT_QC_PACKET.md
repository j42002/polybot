# ChatGPT QC packet, round 3: Polybot Quant Lab (PR #17)

- **Reviewed so far:** round 1 at `82f8f83` (changes requested), round 2 at `4a9fec4` (conditional approval).
- **This round:** the round-2 corrections, plus `main` merged into the branch.
- **Status:** not merged. QL-0002 not activated. PAPER_ONLY, $0, no new collection, schedule, credentials or live execution, and no frozen-strategy change.
- **Records:** QL-0001 v1, v2 and v3 are preserved unchanged, and the verdict stays INCONCLUSIVE.

## Round-2 blockers

| File | Your request | Done | Evidence |
|---|---|---|---|
| `integrity.py` | Check earliness too; `logged_utc` is recording time | Rows recorded more than 30s **before** the nominal decision now fail as EARLY_FEATURES, alongside LATE_FEATURES and LOOKAHEAD. A `TIMESTAMP_SEMANTICS` statement goes into every QL-0002 record: recording time is an upper bound on acquisition, so it rules out look-ahead; per-input acquisition times are not logged (stated limitation). QL-0001 re-checked under the new rule: 0 failures, numbers unchanged (no new record written). | `test_early_and_late_timestamps_are_flagged` |
| `sandbox.py` | Remove the bypass; start without credentials before imports | The `trusted_only` parameter is **removed**: the manifest check always runs. New `run_study.py` launches a **fresh `python -I`** with an allowlisted environment (no key, token, webhook or secret names) and fails closed in the child **before importing any research module**. The in-sandbox scrub remains as a second layer. The code manifest now uses a root fixed at import, so redirecting the data folder cannot change it (a bug the new tests found). | `test_launcher_child_starts_without_credentials` (also asserts there is no bypass parameter) |
| `test_safety.py` | Exemption only for the exact file and declaration | `scan_body()` exempts only `lab/quant/security/sandbox.py`. Even there, it exempts only a single marked block that must parse as exactly one `BLOCKED_MODULE_ROOTS = {<string literals>}` assignment. A marker in any other file is ignored, and extra code inside the block is refused. | `test_deny_list_exemption_is_exact` |
| `registry.py` | Tie approval to an owner-confirmed commit; canonical path; enforce at save | **Canonical path:** `lab/quant/prereg/<EXP_ID>.md`; drafts are never valid. **Approval evidence** (`verify_approval_commit`, gathered with git before the sandbox): exactly one commit ever touched the file; its message carries `Owner-Approved-By: Jacob` and `Owner-Confirmation:`; the committed copy's sha256 equals the recorded one; the commit time and the approval time are both before the first data. **Save-time enforcement:** `save()` recomputes the allowed verdict and raises `VerdictNotAllowed` on any mismatch. Any integrity failure now caps REFUTED as well as PROMISING and REPLICATED at INCONCLUSIVE. **Residual gap (stated):** the trailer attests identity but does not prove it cryptographically; signed commits would close it (owner decision). | `test_ql0002_refuses_unconfirmed_or_edited_prereg` (no trailer / edited after approval / approved after the data), `test_save_refuses_a_verdict_the_evidence_does_not_allow` |
| `ql0002_confirmatory.py` | Implement and test the runner | **Implemented.** `analyse()` is pure; `run()` handles the guard, git evidence, sandbox, record and save. **Synthetic tests in a temporary git repo with a real approval commit:** model better → REPLICATED IN SIMULATION; model the same → INCONCLUSIVE; model worse → REFUTED; 12 days → INCOMPLETE → INCONCLUSIVE; 40 days → only the first 30 used; pre-freeze rows (a deliberately perfect fake model) never used. | `test_ql0002_runner_on_synthetic_data[*]`, `test_ql0002_too_few_days_is_incomplete`, `test_ql0002_only_first_30_days_and_window_respected` |
| PR | `mergeable: false` | A trial merge of current `main` into the branch had **no conflicts**. `main` is now merged into `quant-lab`, and tests were rerun after the merge. | merge commit on the branch |

## QL-0002 clarifications (prereg draft updated)

- **Primary sample:** **all valid 4:00 rows** in the window, not only rows matched with 3:30. A qualifying day has at least 100 valid 4:00 rows.
- **Maximum observation window:** **60 calendar days** from `FREEZE_TS`. The sample is the first 30 qualifying days; fewer than 30 by day 60 → INCOMPLETE → INCONCLUSIVE.
- **Secondary (reported only):** 3:30 on rounds that also have a valid 4:00 row, within the sample days, BH with the primary.
- **Approval procedure:** written into the draft (§ header), matching the code checks.
- **Power:** the 99.75% figure is stated as a preliminary estimate from 9 days, not a guarantee.

## Tests

- Exact CI pins (Python 3.12.3, numpy 2.4.6, pandas 2.3.3, scipy 1.17.1, requests 2.32.3, pillow 12.0.0, pytest 9.0.1): **84 passed** before the merge with `main`. The rerun after the merge is in the commit message.
- Legacy scoring and wording tests (v10, v18, v21, guard): pass.
- **Mutation checks this round,** each bug planted with the manifest rebuilt so that only its target test can fail:
  - early check removed → early/late test fails;
  - launcher passing the full environment → launcher test fails;
  - exemption keyed on the marker → exact-exemption test fails;
  - trailer check off → refusal test fails;
  - save enforcement off → save test fails;
  - runner verdict broken → synthetic test fails.

## Decisions for Jacob (after your QC)

1. Merge PR #17.
2. Approve QL-0002 by direct confirmation, using the procedure above.
3. Optional: require signed commits for prereg approvals.

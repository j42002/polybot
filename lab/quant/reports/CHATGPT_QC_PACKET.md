# ChatGPT QC packet, round 5: Polybot Quant Lab (PR #17)

- **Round 3 verdict (head `2632c76`):** integration approved as a dormant offline lab; four safeguards required before QL-0002 can be activated.
- **This round:** those four safeguards.
- **Status:** not merged. QL-0002 not activated. PAPER_ONLY, $0, no new collection, schedules, credentials or live execution, and no frozen-strategy change.
- **Records:** QL-0001 v1, v2 and v3 are preserved, and the verdict stays INCONCLUSIVE.

## The four safeguards

| # | Request | Done | Evidence |
|---|---|---|---|
| 1 | No interim performance before 30 qualifying days or window expiry | `stopping()` uses only row **counts** per **completed** day (a day counts after it ends). While COLLECTING, `run()` returns only `{status, qualifying_days, days_needed, window_end, note}`: no outcomes or scores, and no record is written. An expired window writes an INCOMPLETE record with **no performance figures** (verdict INCONCLUSIVE). | `test_ql0002_no_interim_look_before_stopping` (asserts the exact progress keys and that the output folder is empty), `test_ql0002_expired_window_is_incomplete_without_scores` |
| 2 | Freeze the exclusion denominator at the stopping date | `STOP_TS` = end of the 30th qualifying day. Analysis rows **and** exclusions are re-read only for `[FREEZE_TS, STOP_TS)`. | `test_ql0002_exclusions_frozen_at_stopping_date`: days 31–40 have every quote unusable, yet the exclusion share is 0.0, the verdict is unchanged and `stop_ts = FREEZE + 30 days` |
| 3 | Pin the analysis code and dependencies to the approval commit | `registry.ANALYSIS_FILES` lists the runner, the QL-0001 scoring it reuses, the adapter, integrity, registry, sandbox, launcher, both vendored statistics files and `requirements.txt`. At the approval commit, each must be **byte-identical** to the running code, and the installed packages must equal that commit's pins. Otherwise PREREG_CODE_CHANGED / PREREG_DEPS_MISMATCH / PREREG_CODE_NOT_PINNED, and the run is refused. | `test_ql0002_refuses_unconfirmed_edited_late_or_unpinned_prereg`: no trailer, approved after the data, a tampered approved code copy, an edited prereg and a numpy version mismatch are each refused |
| 4 | Require the credential-free launcher | `sandbox.require_launcher()`: official records (`lab/quant/experiments`) are refused unless the process is the launcher's isolated child (`sys.flags.isolated` and the launcher marker). Both QL-0001 and QL-0002 enforce it. README and CAPABILITIES now say "required" and restate that the sandbox is an accident guard, not a security boundary. | `test_official_records_require_the_launcher`; end-to-end: `run_study.py QL-0001` with fake `GEMINI_API_KEY` and `DISCORD_WEBHOOK` set ran clean (rc 0), wrote a valid record to a scratch folder, INCONCLUSIVE, 0 integrity failures |

**Note from the end-to-end run:** the scratch QL-0001 numbers (+0.00515 at 4:00, +0.00176 at 3:30) differ slightly from the committed v3 (+0.00521 / +0.00111). The reason is that `data/checkpoints.csv` has grown since v3 was recorded; `registry.verify()` reports exactly that. No official record was written; v3 stands as recorded with its input hashes.

## Round 4 corrections

| # | Request | Done | Evidence |
|---|---|---|---|
| 1 | `run_study.py` crashed on the progress-only response | The child now prints `{"record": null, "progress": {...}}` when a study returns no record. | `test_launcher_child_reports_progress_without_a_record` |
| 2 | Missing data gave a premature UNTESTED record | Missing approved data before the 60-day window ends returns COLLECTING progress (0 qualifying days) and writes nothing. After the window ends: UNTESTED record with no scores. | `test_ql0002_missing_data_during_collection_writes_nothing` |
| 3 | Enforce the launcher inside `registry.save()` | `save()` calls `require_launcher(out_dir)` first, so no study can write an official record outside `run_study.py`. | `test_registry_save_itself_requires_the_launcher` (cleans up even if it fails) |
| 4 | The approval test would fail after a legitimate activation | It now checks that an empty config always refuses, that the shipped config refuses only while dormant, and that a draft never validates (if the draft still exists). | `test_ql0002_refuses_to_run_until_approved` |
| — | Sync with `main` | `main` is merged into the branch; the PR is mergeable. | See the PR status |

- **Mutation checks:** removing each of fixes 1–3 makes its test fail.
- **Tests:** 89 passed in the exact CI pins, and 89 in local Python 3.13.
- **End to end:** the launcher still runs QL-0001 cleanly with a fake key set. The result is INCONCLUSIVE, written to a scratch folder.
- **Experiments folder:** only QL-0001 v1, v2 and v3.

## Tests

- Exact CI pins (Python 3.12.3, numpy 2.4.6, pandas 2.3.3, scipy 1.17.1): **89 passed** (86 in round 3).
- Local Python 3.13 environment: 89 passed. Dependency-pin tests fake the reported package versions, so they don't depend on the environment.
- The synthetic QL-0002 runs use a temporary git repo whose approval commit contains copies of every pinned file.

## For Jacob

- **Merge PR #17** as a dormant offline lab: ChatGPT recommended yes in round 3.
- **QL-0002:** all requested safeguards are now in place. Activation still needs your direct approval through the procedure in the prereg draft.
- **Optional:** signed approval commits.

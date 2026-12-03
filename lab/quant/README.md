# Polybot Quant Lab (proof of concept)

An offline research layer beside Polybot. It reads committed records, runs studies inside a fail-closed sandbox, and writes immutable experiment records.
- It never trades, never fetches, never schedules, and never changes a frozen experiment.
- No verdict it produces permits real money (`permits_trading` is always false).

- **Why and what:** `ARCHITECTURE.md`
- **Vibe-Trading audit:** `CAPABILITIES.md`
- **First study:** `reports/QL-0001.md`
- **ChatGPT QC packet:** `reports/CHATGPT_QC_PACKET.md`

## Layout

| Path | Contents |
|---|---|
| `security/sandbox.py` | no network, no broker/LLM/HTTP imports, no subprocess, writes only to `experiments/`; dataset allowlist |
| `adapters/polybot_binary.py` | committed Polybot CSVs → typed binary-contract rows; official settlement only; `DataUnavailable` fails closed |
| `research/registry.py` | immutable records, verdict caps, `verify()` re-hashes inputs |
| `research/ql0001_calibration.py` | QL-0001 study |
| `validation/integrity.py` | look-ahead, leakage, costs, sample, multiple testing, holdout, blocks, baseline, too-good checks |
| `vendor/vibe_trading/` | two upstream files, unmodified, sha256-pinned (`PROVENANCE.json`), MIT `LICENSE` |
| `experiments/` | `QL-0001-v1.json`, `QL-0001-v2.json`, `QL-0001-v3.json` (current); records are never overwritten |
| `prereg/` | `QL-0002_DRAFT.md` (not approved) |
| `research/ql0002_confirmatory.py` | complete runner, tested on synthetic data; refuses to run until an owner-committed, hash-matched prereg and freeze date exist |
| `run_study.py` | **required** entry point: launches a study in a fresh `python -I` with a credential-free environment, before any research import |
| `memory/`, `fixtures/` | reserved |

## Run (offline)

Needs `lab/quant/requirements.txt`: numpy 2.4.6, pandas 2.3.3, scipy 1.17.1, installed by the team-checks run. The full test suite was run in exactly that environment (Python 3.12, the CI pins, no other scientific packages); see the QC packet.

Code changes: the sandbox refuses to run if any `.py` under `lab/quant` differs from `security/TRUSTED_CODE.json`. After a change is reviewed, regenerate the manifest with `python -c "import sys,json; sys.path.insert(0,'lab/quant'); from security import sandbox as s; d=json.load(open(s.TRUSTED)); d['files']=s.code_hashes(); json.dump(d,open(s.TRUSTED,'w'),indent=1)"` in the same reviewed commit.

- **Required:** `python lab/quant/run_study.py QL-0001`. Official records in `lab/quant/experiments/` can only be written from the launcher's fresh, credential-free, isolated interpreter (`sandbox.require_launcher`). Calling a study directly is refused for official records. Tests write only to temporary folders. The launcher writes the next record into `lab/quant/experiments/`. It refuses to overwrite an existing version; bump `VERSION` for a new run.
- `python -m pytest -q tests` runs every Polybot test, including the 14 Quant Lab gates in `tests/test_quant_lab.py`.

## Rollback

- **Before merge:** the work lives on local branch `quant-lab` (not pushed). To discard it: `git checkout main && git branch -D quant-lab`.
- **After a merge:** `git revert <merge-commit>`. That removes `lab/quant/` and `tests/test_quant_lab.py`, and undoes the one-line exclusion added to `tests/test_safety.py`.
- **Nothing else depends on the lab.** No workflow, schedule, secret, data file or frozen file was changed, so a revert has no side effects.
- If CI later installs numpy/pandas/scipy for these tests, the revert also removes that line from `team-checks.yml`.

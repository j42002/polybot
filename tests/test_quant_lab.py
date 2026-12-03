"""Polybot Quant Lab security and integrity gates. Offline; no network. Needs numpy, pandas, scipy."""
import hashlib
import json
import os
import re
import shutil
import socket
import subprocess
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUANT = os.path.join(ROOT, "lab", "quant")
VENDOR = os.path.join(QUANT, "vendor", "vibe_trading")
sys.path[:0] = [ROOT, QUANT, os.path.join(QUANT, "research"), VENDOR]
import numpy as np  # noqa: E402  (hard import: missing scientific deps must FAIL CI, never skip)
from security import sandbox as sb  # noqa: E402
from research import registry  # noqa: E402
from validation import integrity  # noqa: E402
import ql0001_calibration as q1  # noqa: E402
import crossvalidation as cv  # noqa: E402
import multipletesting as mt  # noqa: E402
import team_checks  # noqa: E402

FROZEN_FILES = ["agent.py", "grade.py", "maker15.py", "backtest15.py", "data/15m/PREREG.md", "data/maker15/PREREG.md"]


def sha(p):
    return hashlib.sha256(open(os.path.join(ROOT, p), "rb").read()).hexdigest()


def lab_code():
    for d, _, fs in os.walk(QUANT):
        for f in fs:
            if f.endswith(".py"):
                yield os.path.join(d, f)


# ---- orders, brokers, network ----
def test_research_code_contains_no_order_path():
    trading_post = re.compile(r"\.(post|put|delete)\([^)\n]*(polymarket|kalshi|clob|/orders?)", re.I)
    for p in lab_code():
        src = open(p, encoding="utf-8").read()
        for pat in team_checks.ORDER_PATTERNS:
            assert not re.search(pat, src, re.I), (p, pat)
        assert not trading_post.search(src), p


def test_broker_and_network_packages_cannot_be_imported(tmp_path):
    import requests  # noqa: F401  (already loaded elsewhere: must still be hidden)
    with sb.sandbox(tmp_path):
        for mod in ("ccxt", "alpaca_trade_api", "ib_insync", "py_clob_client", "src.trading.service", "langchain", "requests"):
            with pytest.raises(sb.BrokerBlocked):
                __import__(mod)
    import requests as again  # restored after the sandbox
    assert again is requests


def test_unauthorized_network_is_rejected_and_restored(tmp_path):
    with sb.sandbox(tmp_path):
        with pytest.raises(sb.NetworkBlocked):
            socket.create_connection(("example.com", 443), timeout=1)
        with pytest.raises(sb.NetworkBlocked):
            socket.getaddrinfo("example.com", 443)
        s = socket.socket()
        with pytest.raises(sb.NetworkBlocked):
            s.connect(("93.184.215.14", 80))
        s.close()
    assert socket.create_connection.__name__ == "create_connection"


def test_subprocess_and_stray_writes_are_blocked(tmp_path):
    with sb.sandbox(tmp_path):
        with pytest.raises(sb.ProcessBlocked):
            subprocess.run(["echo", "x"])
        with pytest.raises(sb.ProcessBlocked):
            os.system("echo x")
        with pytest.raises(sb.WriteBlocked):
            open(os.path.join(ROOT, "agent.py"), "a")
        with open(tmp_path / "ok.json", "w") as f:
            f.write("{}")
        assert open(os.path.join(ROOT, "agent.py")).read(10)          # reading is fine


# ---- data ----
def test_unapproved_dataset_fails_closed():
    with pytest.raises(sb.DataNotApproved):
        sb.approved_path("wallet_keys")


def test_missing_data_records_untested(tmp_path, monkeypatch):
    monkeypatch.setitem(sb.APPROVED_DATASETS, "checkpoints", "data/does_not_exist.csv")
    rec, path = q1.run(out_dir=str(tmp_path))
    assert rec.verdict == "UNTESTED" and any(f.startswith("MISSING_DATA") for f in rec.integrity["failures"])
    assert rec.permits_trading is False and os.path.exists(path)


# ---- reproducibility, provenance, evidence ----
def test_results_reproducible_and_frozen_files_untouched(tmp_path):
    before = {p: sha(p) for p in FROZEN_FILES}
    a, _ = q1.run(out_dir=str(tmp_path), save=False)
    b, _ = q1.run(out_dir=str(tmp_path), save=False)
    key = lambda r: json.dumps([r.results, r.integrity, r.verdict, r.datasets], sort_keys=True, default=str)
    assert key(a) == key(b)
    assert {p: sha(p) for p in FROZEN_FILES} == before


def test_committed_record_matches_its_inputs_or_says_so():
    path = os.path.join(QUANT, "experiments", "QL-0001-v3.json")
    rec = json.load(open(path))
    assert rec["code_commit"] and len(rec["code_commit"]) == 40 and rec["permits_trading"] is False
    assert {d["key"] for d in rec["datasets"]} == {"checkpoints", "results"} and all(len(d["sha256"]) == 64 for d in rec["datasets"])
    assert rec["vendor"]["commit"].startswith("7ee39fc")
    # data files grow every 20 minutes; verify() must name exactly which inputs changed rather than pass silently
    assert set(registry.verify(path)) <= {"checkpoints", "results"}


def test_tampered_input_is_detected(tmp_path):
    os.makedirs(tmp_path / "data")
    for f in ("checkpoints.csv", "results.csv"):
        shutil.copy(os.path.join(ROOT, "data", f), tmp_path / "data" / f)
    rec = registry.Record("T", 1, "q", "h", "r", "f", "exploratory",
                          [{"key": "results", "path": "data/results.csv", "sha256": registry.sha256_file(str(tmp_path / "data" / "results.csv"))}],
                          "c", [], [], {}, {"failures": []}, "UNTESTED")
    p = registry.save(rec, str(tmp_path))
    assert registry.verify(p, root=str(tmp_path)) == []
    with open(tmp_path / "data" / "results.csv", "a") as f:
        f.write("tampered\n")
    assert registry.verify(p, root=str(tmp_path)) == ["results"]


def test_evidence_is_never_overwritten(tmp_path):
    rec = registry.Record("X", 1, "q", "h", "r", "f", "exploratory", [], "c", [], [], {}, {"failures": []}, "UNTESTED")
    registry.save(rec, str(tmp_path))
    with pytest.raises(registry.EvidenceExists):
        registry.save(rec, str(tmp_path))


def test_vendored_files_match_pinned_upstream():
    prov = json.load(open(os.path.join(VENDOR, "PROVENANCE.json")))
    assert prov["commit"] == "7ee39fc034287a390dc6e5da4b6095f779660f2b" and prov["modified"] is False
    for name, meta in prov["files"].items():
        assert registry.sha256_file(os.path.join(VENDOR, name)) == meta["sha256"], name
    assert open(os.path.join(VENDOR, "LICENSE")).read().startswith("MIT License")


# ---- statistical integrity ----
def test_leakage_is_detectable_and_missing_timestamps_fail():
    rows = [{"feature_ts": 25, "decision_ts": 5, "outcome_ts": 20},      # read after the outcome was known
            {"feature_ts": 1, "decision_ts": 5, "outcome_ts": 3},        # outcome before decision
            {"feature_ts": 50, "decision_ts": 5, "outcome_ts": 100},     # read 45s late
            {"feature_ts": None, "decision_ts": 5, "outcome_ts": 100}]   # no evidence
    f = integrity.timestamps(rows)
    for code in ("LOOKAHEAD", "LEAKAGE", "LATE_FEATURES", "UNVERIFIED_TIMESTAMPS"):
        assert any(x.startswith(code) for x in f), code
    assert integrity.timestamps([]) and integrity.timestamps([])[0].startswith("UNVERIFIED")
    bad = cv.Split(train=np.arange(0, 51), test=np.arange(50, 60), purged=0, embargoed=0, test_bounds=(50, 59))
    assert not cv.detect_boundary_leakage(bad).clean                       # off-by-one shared index caught
    for s in cv.purged_walk_forward_splits(100, n_folds=5):
        assert cv.detect_boundary_leakage(s).clean


def test_profitable_looking_invalid_result_is_rejected():
    fake = {"n": 40, "win_rate": 0.95, "pnl_claimed": True, "costs_included": True, "n_hypotheses": 20,
            "multiple_testing": "BH", "chronological_holdout": True, "baseline": "market",   # self-reported flags only
            "blocks": 2, "rows": [{"feature_ts": 25, "decision_ts": 5, "outcome_ts": 20}]}
    f = integrity.validate(fake)
    for code in ("SMALL_SAMPLE", "NO_COSTS", "MULTIPLE_TESTING", "NO_HOLDOUT", "FEW_BLOCKS", "NO_BASELINE", "IMPLAUSIBLE", "LOOKAHEAD"):
        assert any(x.startswith(code) for x in f), code
    assert registry.final_verdict("PROMISING — UNCONFIRMED", "exploratory", f) == "INCONCLUSIVE"
    assert registry.final_verdict("REPLICATED IN SIMULATION", "exploratory", []) == "PROMISING — UNCONFIRMED"
    # best of 200 pure-noise strategies looks good alone, but does not survive deflation for the search
    rng = np.random.default_rng(1)
    sharpes = [float(x.mean() / x.std(ddof=1)) for x in rng.normal(0, 1, (200, 250))]
    d = mt.deflated_sharpe_ratio(max(sharpes), n_trials=200, n_observations=250, trial_sharpe_std=float(np.std(sharpes)))
    assert max(sharpes) > 0.15 and not d.survives


def test_no_verdict_permits_trading(tmp_path):
    rec = registry.Record("Y", 1, "q", "h", "r", "f", "confirmatory", [], "c", [], [], {}, {"failures": []}, "REPLICATED IN SIMULATION",
                          prereg="x", permits_trading=True)
    with pytest.raises(AssertionError):
        registry.save(rec, str(tmp_path))


# ---- QC round 1 additions ----
def test_trusted_code_manifest_is_current_and_enforced(tmp_path, monkeypatch):
    sb.assert_trusted()                                   # fails CI if lab code changed without a reviewed manifest
    real = sb.code_hashes()
    monkeypatch.setattr(sb, "code_hashes", lambda: {**real, "lab/quant/evil.py": "0" * 64})
    with pytest.raises(sb.UntrustedCode):
        with sb.sandbox(tmp_path):
            pass


def test_sandbox_runs_credential_free(tmp_path, monkeypatch):
    monkeypatch.setenv("DISCORD_RESEARCH_WEBHOOK", "https://example.invalid/x")
    monkeypatch.setenv("GEMINI_API_KEY", "not-a-real-key")
    monkeypatch.setenv("GITHUB_TOKEN", "not-a-real-token")
    with sb.sandbox(tmp_path):
        assert not [k for k in os.environ if sb.SECRET_ENV.search(k)]
    assert os.environ["GEMINI_API_KEY"] == "not-a-real-key"           # restored afterwards


def test_sign_flip_test_is_exact_and_null_based():
    d = np.array([1.0, 1.0, 1.0, 1.0, 1.0])
    p, k = q1.sign_flip_p(d, ["a", "b", "c", "d", "e"])
    assert k == 5 and p == 1 / 32                         # only the identity pattern reaches the observed sum
    p0, _ = q1.sign_flip_p(np.array([1.0, -1.0, 1.0, -1.0]), ["a", "b", "c", "d"])
    assert p0 > 0.5                                       # no effect: not significant


def test_v3_record_matches_rounds_and_reports_exclusions():
    rec = json.load(open(os.path.join(QUANT, "experiments", "QL-0001-v3.json")))
    m = rec["results"]["matching"]
    assert m["240"]["matched"] == m["210"]["matched"] == rec["results"]["by_checkpoint"]["240"]["n"] == rec["results"]["by_checkpoint"]["210"]["n"]
    ex = rec["results"]["exclusions"]["by_checkpoint"]
    assert {"240", "210"} <= set(ex) and all("excluded_share" in ex[k] for k in ("240", "210"))
    assert all("p_sign_flip_one_sided" in rec["results"]["by_checkpoint"][k] for k in ("240", "210"))
    for v in ("QL-0001-v1.json", "QL-0001-v2.json"):          # originals preserved
        assert os.path.exists(os.path.join(QUANT, "experiments", v))


def test_ql0002_refuses_to_run_until_approved():
    """Holds before and after legitimate activation: an empty config always refuses, a draft never validates."""
    import ql0002_confirmatory as q2
    with pytest.raises(q2.NotApproved):
        q2.run(config={"prereg": "", "prereg_sha256": "", "freeze_ts": None})
    if not q2.CONFIG["prereg"]:                                     # dormant: the shipped config refuses too
        with pytest.raises(q2.NotApproved):
            q2.run()
    draft = os.path.join(QUANT, "prereg", "QL-0002_DRAFT.md")
    if os.path.exists(draft):
        assert registry.prereg_failures("lab/quant/prereg/QL-0002_DRAFT.md", registry.sha256_file(draft), 1797000000,
                                        exp_id="QL-0002")              # a draft never validates
        assert "Status: DRAFT" in open(draft, encoding="utf-8").read()


# ---- QC round 2: QL-0002 runner on synthetic data, owner-commit approval, save-time enforcement ----
import csv as _csv  # noqa: E402
from datetime import datetime as _dt, timezone as _tz  # noqa: E402

FREEZE = 1798761600          # 2027-01-01T00:00Z (synthetic)


def _git(root, *args, date=None):
    env = dict(os.environ, GIT_AUTHOR_DATE=date or "", GIT_COMMITTER_DATE=date or "")
    if not date:
        env.pop("GIT_AUTHOR_DATE"); env.pop("GIT_COMMITTER_DATE")
    subprocess.run(["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=t@t", *args],
                   check=True, capture_output=True, env=env)


def _approved_repo(root, trailer=True, approve_ts=FREEZE - 3600, tamper_code=False):
    pre = root / "lab" / "quant" / "prereg"
    pre.mkdir(parents=True)
    iso = _dt.fromtimestamp(approve_ts, _tz.utc).strftime("%Y-%m-%dT%H:%MZ")
    f = pre / "QL-0002.md"
    f.write_text(f"# QL-0002\nStatus: APPROVED\nApproved by: Jacob\nApproved (UTC): {iso}\n")
    for rel in registry.ANALYSIS_FILES:                                 # the approval commit pins the analysis code
        dst = root / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(os.path.join(ROOT, rel), dst)
    if tamper_code:
        with open(root / "lab/quant/research/ql0002_confirmatory.py", "a") as fh:
            fh.write("# approved copy differs from the running code\n")
    _git(root, "init", "-q")
    _git(root, "add", "-A")
    msg = "approve QL-0002" + ("\n\nOwner-Approved-By: Jacob\nOwner-Confirmation: direct chat 2026-12-31" if trailer else "")
    _git(root, "commit", "-q", "-m", msg, date=_dt.fromtimestamp(approve_ts, _tz.utc).isoformat())
    return {"prereg": "lab/quant/prereg/QL-0002.md", "prereg_sha256": registry.sha256_file(str(f)),
            "freeze_ts": FREEZE, "root": str(root)}


def _pinned_versions(monkeypatch, override=None):
    """Make dependency pins environment-independent: report the versions requirements.txt pins (or overrides)."""
    pins = dict(l.split("==") for l in open(os.path.join(QUANT, "requirements.txt")).read().split() if "==" in l)
    pins.update(override or {})
    import importlib.metadata as md
    monkeypatch.setattr(md, "version", lambda name: pins.get(name, "0"))


def _synthetic(root, days=30, per_day=100, mode="better", seed=7, start=FREEZE, pre_freeze_days=2, bad_from_day=None):
    rng = np.random.default_rng(seed)
    (root / "data").mkdir(exist_ok=True)
    cps, res = [], []
    for d in range(-pre_freeze_days, days):
        for i in range(per_day):
            t = start + d * 86400 + i * 300
            p = rng.uniform(0.1, 0.9)
            won = rng.random() < p
            slug = f"btc-updown-5m-{t}"
            res.append({"slug": slug, "winner": "Up" if won else "Down"})
            for sl in (240, 210):
                good = np.clip(p + rng.normal(0, 0.02), 0.02, 0.98)
                bad = np.clip(p + rng.normal(0, 0.25), 0.02, 0.98)
                if d < 0:                                   # before the freeze: absurdly good model (must be ignored)
                    model, mid = float(won) * 0.98 + 0.01, bad
                else:
                    model, mid = {"better": (good, bad), "same": (bad, bad), "worse": (bad, good)}[mode]
                cps.append({"logged_utc": _dt.fromtimestamp(t + 300 - sl + 1, _tz.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                            "slug": slug, "t_start": t, "secs_left": sl, "model_up": round(float(model), 6),
                            "up_bid": round(float(mid) - 0.005, 6), "up_ask": round(float(mid) + 0.005, 6),
                            "quote_src": "none" if bad_from_day is not None and d >= bad_from_day else "us_bbo",
                            "model_id": "rw-m1.4-c0.88-b15"})
    for name, rows in (("checkpoints.csv", cps), ("results.csv", res)):
        with open(root / "data" / name, "w", newline="") as f:
            w = _csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader(); w.writerows(rows)


AFTER_ALL = FREEZE + 70 * 86400


def _run_q2(tmp_path, monkeypatch, cfg, now=AFTER_ALL):
    import ql0002_confirmatory as q2
    monkeypatch.setattr(sb, "ROOT", cfg["root"])                     # adapter reads the synthetic data/
    _pinned_versions(monkeypatch)
    out = tmp_path / "out"; out.mkdir(exist_ok=True)
    return q2.run(out_dir=str(out), config=cfg, now=now)


@pytest.mark.parametrize("mode,expected", [("better", "REPLICATED IN SIMULATION"), ("same", "INCONCLUSIVE"), ("worse", "REFUTED")])
def test_ql0002_runner_on_synthetic_data(tmp_path, monkeypatch, mode, expected):
    root = tmp_path / "repo"; root.mkdir()
    cfg = _approved_repo(root)
    _synthetic(root, mode=mode)
    rec, path = _run_q2(tmp_path, monkeypatch, cfg)
    assert rec.verdict == expected, (rec.verdict, rec.integrity, rec.results.get("primary"))
    assert rec.results["primary"]["days"] == 30 and len(rec.results["sample_days"]) == 30
    assert rec.first_data_ts >= FREEZE                                # pre-freeze rows never used
    ap = rec.prereg_approval
    assert ap["trailers_ok"] and ap["pins_checked"] and not ap["code_mismatch"] and not ap["deps_mismatch"]
    assert os.path.exists(path)


def test_ql0002_no_interim_look_before_stopping(tmp_path, monkeypatch):
    root = tmp_path / "repo"; root.mkdir()
    cfg = _approved_repo(root)
    _synthetic(root, days=20, mode="better")
    rec, progress = _run_q2(tmp_path, monkeypatch, cfg, now=FREEZE + 21 * 86400)
    assert rec is None and progress["status"] == "COLLECTING" and progress["qualifying_days"] == 20
    assert set(progress) == {"status", "qualifying_days", "days_needed", "window_end", "note"}    # no scores at all
    assert not list((tmp_path / "out").iterdir())                                                   # no record written


def test_ql0002_expired_window_is_incomplete_without_scores(tmp_path, monkeypatch):
    root = tmp_path / "repo"; root.mkdir()
    cfg = _approved_repo(root)
    _synthetic(root, days=12, mode="better")
    rec, _ = _run_q2(tmp_path, monkeypatch, cfg, now=FREEZE + 61 * 86400)
    assert rec.verdict == "INCONCLUSIVE" and any(f.startswith("INCOMPLETE") for f in rec.integrity["failures"])
    assert "primary" not in rec.results and rec.results["collection"]["status"] == "EXPIRED_INCOMPLETE"


def test_ql0002_exclusions_frozen_at_stopping_date(tmp_path, monkeypatch):
    root = tmp_path / "repo"; root.mkdir()
    cfg = _approved_repo(root)
    _synthetic(root, days=40, mode="better", bad_from_day=30)          # days 31-40: every quote unusable
    rec, _ = _run_q2(tmp_path, monkeypatch, cfg)
    assert rec.verdict == "REPLICATED IN SIMULATION"
    assert rec.results["primary_exclusions_to_stop"]["excluded_share"] == 0.0
    assert rec.results["sample_days"][0] == "2027-01-01" and rec.results["sample_days"][-1] == "2027-01-30"
    assert rec.results["collection"]["stop_ts"] == FREEZE + 30 * 86400


def test_ql0002_refuses_unconfirmed_edited_late_or_unpinned_prereg(tmp_path, monkeypatch):
    import ql0002_confirmatory as q2
    _pinned_versions(monkeypatch)
    cases = [dict(trailer=False), dict(approve_ts=FREEZE + 3600), dict(tamper_code=True)]
    for i, kw in enumerate(cases):
        root = tmp_path / f"r{i}"; root.mkdir()
        with pytest.raises(q2.NotApproved):
            q2.run(out_dir=str(tmp_path), config=_approved_repo(root, **kw))
    root = tmp_path / "edited"; root.mkdir()
    cfg = _approved_repo(root)
    with open(root / cfg["prereg"], "a") as f:
        f.write("tweak\n")
    with pytest.raises(q2.NotApproved):
        q2.run(out_dir=str(tmp_path), config=cfg)
    root = tmp_path / "deps"; root.mkdir()
    cfg = _approved_repo(root)
    _pinned_versions(monkeypatch, {"numpy": "9.9.9"})                  # installed numpy differs from the pin
    with pytest.raises(q2.NotApproved):
        q2.run(out_dir=str(tmp_path), config=cfg)


def test_official_records_require_the_launcher():
    import ql0002_confirmatory  # noqa: F401
    with pytest.raises(sb.LauncherRequired):
        q1.run()                                                     # default out_dir = lab/quant/experiments
    assert not sb.launched()


def test_registry_save_itself_requires_the_launcher():
    rec = registry.Record(id="QL-TEST", version=1, question="q", hypothesis="h", rationale="r", fails_if="f",
                          kind="exploratory", datasets=[], code_commit="x", methodology=[], limitations=[],
                          results={}, integrity={"failures": []}, verdict="UNTESTED")
    target = os.path.join(sb.LAB_OUT, "QL-TEST-v1.json")
    assert not os.path.exists(target)
    try:
        with pytest.raises(sb.LauncherRequired):
            registry.save(rec, sb.LAB_OUT)
    finally:
        if os.path.exists(target):                                  # never leave a test record in official evidence
            os.remove(target)


def test_ql0002_missing_data_during_collection_writes_nothing(tmp_path, monkeypatch):
    root = tmp_path / "repo"; root.mkdir()
    cfg = _approved_repo(root)                                     # approved, but no data/ yet
    rec, progress = _run_q2(tmp_path, monkeypatch, cfg, now=FREEZE + 5 * 86400)
    assert rec is None and progress["status"] == "COLLECTING" and progress["qualifying_days"] == 0
    assert not list((tmp_path / "out").iterdir())
    rec, _ = _run_q2(tmp_path, monkeypatch, cfg, now=FREEZE + 61 * 86400)    # after the window: recorded, no scores
    assert rec.verdict == "UNTESTED" and "primary" not in rec.results


def test_launcher_child_reports_progress_without_a_record(monkeypatch, capsys):
    import json as _json, types, run_study
    fake = types.ModuleType("fake_collecting_study")
    fake.run = lambda out_dir=None: (None, {"status": "COLLECTING", "qualifying_days": 3})
    monkeypatch.setitem(sys.modules, "fake_collecting_study", fake)
    monkeypatch.setitem(run_study.STUDIES, "QL-FAKE", "fake_collecting_study")
    for k in list(os.environ):
        if run_study.SECRET.search(k):
            monkeypatch.delenv(k)
    monkeypatch.setattr(sys, "path", list(sys.path))
    run_study.child("QL-FAKE", "")
    out = _json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert out == {"record": None, "progress": {"status": "COLLECTING", "qualifying_days": 3}}


def test_save_refuses_a_verdict_the_evidence_does_not_allow(tmp_path):
    rec = registry.Record("Z", 1, "q", "h", "r", "f", "exploratory", [], "c", [], [], {},
                          {"failures": ["NO_BASELINE: x"]}, "PROMISING — UNCONFIRMED")
    with pytest.raises(registry.VerdictNotAllowed):
        registry.save(rec, str(tmp_path))
    rec.verdict = "REFUTED"
    with pytest.raises(registry.VerdictNotAllowed):
        registry.save(rec, str(tmp_path))


def test_early_and_late_timestamps_are_flagged():
    f = integrity.timestamps([{"feature_ts": 0, "decision_ts": 100, "outcome_ts": 200},
                              {"feature_ts": 140, "decision_ts": 100, "outcome_ts": 200}])
    assert any(x.startswith("EARLY_FEATURES") for x in f) and any(x.startswith("LATE_FEATURES") for x in f)


def test_launcher_child_starts_without_credentials(monkeypatch):
    sys.path.insert(0, QUANT)
    import run_study
    monkeypatch.setenv("GEMINI_API_KEY", "not-a-real-key")
    monkeypatch.setenv("DISCORD_WEBHOOK", "https://example.invalid/x")
    r = run_study.launch("", probe=True)
    assert r.returncode == 0, r.stderr
    keys = json.loads(r.stdout)
    assert not [k for k in keys if run_study.SECRET.search(k)] and "GEMINI_API_KEY" not in keys
    import inspect
    assert "trusted_only" not in inspect.signature(sb.sandbox).parameters     # no bypass option

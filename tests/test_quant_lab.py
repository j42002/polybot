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
np = pytest.importorskip("numpy")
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
    path = os.path.join(QUANT, "experiments", "QL-0001-v2.json")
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
def test_leakage_is_detectable():
    rows = [{"feature_ts": 10, "decision_ts": 5, "outcome_ts": 20}, {"feature_ts": 1, "decision_ts": 5, "outcome_ts": 3}]
    f = integrity.lookahead(rows) + integrity.outcome_order(rows)
    assert any(x.startswith("LOOKAHEAD") for x in f) and any(x.startswith("LEAKAGE") for x in f)
    bad = cv.Split(train=np.arange(0, 51), test=np.arange(50, 60), purged=0, embargoed=0, test_bounds=(50, 59))
    assert not cv.detect_boundary_leakage(bad).clean                       # off-by-one shared index caught
    for s in cv.purged_walk_forward_splits(100, n_folds=5):
        assert cv.detect_boundary_leakage(s).clean


def test_profitable_looking_invalid_result_is_rejected():
    fake = {"n": 40, "win_rate": 0.95, "pnl_claimed": True, "costs_included": False, "n_hypotheses": 20,
            "chronological_holdout": False, "blocks": 2, "rows": [{"feature_ts": 9, "decision_ts": 5, "outcome_ts": 20}]}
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

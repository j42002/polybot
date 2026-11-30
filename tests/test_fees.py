"""Judged fee formulas cannot change silently; the fee sensitivity report reproduces the official 5m total.
Run: python -m pytest -q tests   (from the repo root)"""
import csv
import hashlib
import inspect
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT, os.path.join(ROOT, "lab", "fees")]
FROZEN_FILE = os.path.join(ROOT, "lab", "fees", "FROZEN_FEES.json")


def current_fingerprints():
    import agent, grade, maker15, backtest15  # noqa: E401
    src = lambda o: hashlib.sha256(inspect.getsource(o).encode()).hexdigest()[:16]
    return {
        "agent.pnl_10": src(agent.pnl_10), "agent.FEE_RATE": str(agent.FEE_RATE),
        "grade.bet_pnl": src(grade.bet_pnl), "grade.breakeven": src(grade.breakeven), "grade.US_FEE": str(grade.US_FEE),
        "maker15.maker_fee": src(maker15.maker_fee), "maker15.settle": src(maker15.settle), "maker15.MAKER_RATE": str(maker15.MAKER_RATE),
        "backtest15.kalshi_fee": src(backtest15.kalshi_fee),
    }


def allowed(frozen):
    """Base fingerprints, overridden only by migrations that name a new experiment version and a note."""
    fp = dict(frozen["fingerprints"])
    for m in frozen.get("migrations", []):
        assert m.get("new_version") and len(m.get("note", "")) > 20, f"migration without version/note: {m}"
        fp.update(m["fingerprints"])
    return fp


def test_judged_fee_formulas_frozen():
    frozen = json.load(open(FROZEN_FILE, encoding="utf-8"))
    now, ok = current_fingerprints(), allowed(frozen)
    changed = {k: (ok.get(k), v) for k, v in now.items() if ok.get(k) != v}
    assert not changed, ("A judged fee formula or constant changed without a migration entry "
                         f"(new experiment version + note) in lab/fees/FROZEN_FEES.json: {changed}")


def test_migration_requires_version_and_note():
    bad = {"fingerprints": {"x": "1"}, "migrations": [{"fingerprints": {"x": "2"}, "note": "short"}]}
    try:
        allowed(bad)
    except AssertionError:
        return
    raise AssertionError("a migration without new_version/note was accepted")


def test_sensitivity_line_a_reproduces_official_total():
    import fee_sensitivity as fs
    path = os.path.join(ROOT, "data", "tickets.csv")
    trades = fs.cohort(list(csv.DictReader(open(path, newline="", encoding="utf-8"))))
    if not trades:
        return
    sc = fs.scenarios(trades)
    logged = round(sum(float(t.get("pnl10") or 0) for t in trades), 2)
    assert abs(sc[0]["total"] - logged) < 0.011, (sc[0], logged)
    assert sc[0]["coef"] == 0.095 and [s["key"] for s in sc] == ["A", "B", "C", "D"]
    assert sc[2]["total"] > sc[0]["total"] > sc[1]["total"] > sc[3]["total"]   # zero > judged > observed > stress


def test_registry_selftest():
    import fee_registry
    fee_registry.selftest()

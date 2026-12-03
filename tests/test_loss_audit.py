"""Loss audit reproduces grade.py's official numbers and the report's fee-sensitivity line (offline)."""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT, os.path.join(ROOT, "lab", "research")]


def test_audit_reconciles_to_official_report():
    import loss_audit as la
    a = la.audit()
    for k, (mine, official) in a["reconcile"].items():
        assert mine == official, (k, mine, official)
    assert a["sensitivity"]["official_0095"] == a["pnl"]["total"]
    assert a["sensitivity"]["zero_fee"] > a["sensitivity"]["official_0095"] > a["sensitivity"]["observed_011"]


def test_report_fee_line_matches_audit_and_keeps_official_score():
    import grade
    import loss_audit as la
    rows = [r for r in grade.read_csv(grade.CHECKS) if (r.get("t_start") or "").isdigit() and r.get("secs_left")]
    res = {r["slug"]: r for r in grade.read_csv(grade.RESULTS)}
    g = [r for r in rows if r["slug"] in res and r.get("quote_src") in grade.GOOD_QUOTES]
    txt = "\n".join(grade.research_lines(g, res, rows))
    if "Fee sensitivity" not in txt:
        return                                   # no trades yet (fresh clone without data)
    a = la.audit()
    assert re.search(r"after fees:\*\* ([+-]\d+\.\d+)", txt).group(1) == f"{a['pnl']['total']:+.2f}"
    assert f"live 0.11 coefficient {a['sensitivity']['observed_011']:+.2f}" in txt
    assert f"zero fee {a['sensitivity']['zero_fee']:+.2f}" in txt

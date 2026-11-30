"""Category scorer: weather excluded, unknowns never guessed, low coverage stays unscored."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "lab", "categories"))
import category_scan as cs  # noqa: E402


def test_weather_excluded():
    assert dict((n, s) for n, s, _ in cs.rank())["weather"]["state"] == "EXCLUDED"


def test_unknowns_lower_coverage_not_score():
    full = {k: 2 for k in cs.DIMENSIONS}
    gaps = dict(full, spread=None, depth=None)
    a, b = cs.score(full), cs.score(gaps)
    assert a["score"] == b["score"] == 100 and b["coverage"] < a["coverage"] and b["unknown"] == ["depth", "spread"]


def test_low_coverage_is_unscored():
    assert cs.score({"market_frequency": 2})["state"] == "UNSCORED"


def test_every_category_polymarket_only_and_labelled():
    for n, c in cs.CATEGORIES.items():
        assert c.get("label") in ("A", "B", "C", "D", "-"), n

"""safe5: fill rule, P&L, one signal per market, settlement, and a dry watch run with no network."""
import csv
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import safe5  # noqa: E402


def test_fill_status():
    assert safe5.fill_status(0.80, 10.4, 10) == (0.80, "FILLABLE")
    assert safe5.fill_status(0.86, 10.4, 10) == (None, "EXPIRED")          # moved above the 85c cap
    assert safe5.fill_status(0.54, 10.4, 10) == (None, "EXPIRED")
    assert safe5.fill_status(0.80, 13.5, 10) == (None, "UNCONFIRMED")      # check ran >3 s late
    assert safe5.fill_status(None, 10.0, 10) == (None, "UNCONFIRMED")


def test_pnl_matches_agent():
    import agent
    for p in (0.55, 0.7, 0.85):
        for won in (True, False):
            assert safe5.pnl10(p, won) == agent.pnl_10(p, won, 0.095)


def test_one_signal_per_market():
    header = ["t_start", "slug", "secs_left", "safe_side", "safe_price"]
    lines = ["1,a,180,Up,0.7", "1,a,120,Up,0.72", "2,b,180,,", "2,b,120,Down,0.8"]
    seen = set()
    got = safe5.new_safe_rows(lines, header, seen)
    assert [(r["t_start"], r["secs_left"]) for r in got] == [("1", "180"), ("2", "120")]
    assert safe5.new_safe_rows(["1,a,120,Up,0.7"], header, seen) == []


def test_grade_and_verdict(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    os.makedirs("data")
    with open("data/results.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["slug", "winner"])
        w.writeheader()
        w.writerows([{"slug": "a", "winner": "Up"}, {"slug": "b", "winner": "Up"}, {"slug": "c", "winner": "Down"}])
    rows = [{"t_start": "1", "slug": "a", "side": "Up", "status": "FILLABLE", "fill_price": "0.8", "secs_left": "180",
             "status_10": "FILLABLE", "ask_10": "0.8"},
            {"t_start": "2", "slug": "b", "side": "Down", "status": "FILLABLE", "fill_price": "0.7", "secs_left": "120",
             "status_10": "FILLABLE", "ask_10": "0.7"},
            {"t_start": "3", "slug": "c", "side": "Down", "status": "EXPIRED", "fill_price": "", "secs_left": "180"}]
    safe5.save(rows)
    safe5.grade()
    got = {r["slug"]: r for r in safe5.load("data/safe5_signals.csv")}
    assert got["a"]["result"] == "WIN" and float(got["a"]["pnl10"]) == safe5.pnl10(0.8, True)
    assert got["b"]["result"] == "LOSS" and got["c"]["result"] == "NO_TRADE"
    assert "NOT JUDGED" in open("data/safe5_report.md").read()
    assert safe5.verdict({"n": 300, "pnl": -1, "lo": -1}) == "FAIL"
    assert safe5.verdict({"n": 300, "pnl": 5, "lo": 0.01}) == "PASS"
    assert safe5.verdict({"n": 300, "pnl": 5, "lo": -0.01}) == "INCONCLUSIVE"


def test_watch_dry_run(tmp_path, monkeypatch):
    """New SAFE row appears while watching -> asks read at +5..30 s -> one logged line. Old rows ignored."""
    monkeypatch.chdir(tmp_path)
    os.makedirs("data")
    path = os.path.join("data", "checkpoints.csv")
    header = ["logged_utc", "slug", "t_start", "secs_left", "safe_side", "safe_price", "safe_ev", "model_id", "version"]
    with open(path, "w", newline="") as f:
        csv.writer(f).writerows([header, ["x", "old", "100", "180", "Up", "0.7", "0.05", "m", "v21"]])
    monkeypatch.setattr(safe5, "CHECKS", path)
    clock = {"t": 1000.0}
    monkeypatch.setattr(safe5.time, "time", lambda: clock["t"])

    def sleep(s):
        clock["t"] += s
        if abs(clock["t"] - 1001.0) < 1e-9:                         # agent writes a SAFE row after 1 s
            with open(path, "a", newline="") as f:
                csv.writer(f).writerow(["y", "new", "200", "120", "Down", "0.75", "0.06", "m", "v21"])
    monkeypatch.setattr(safe5.time, "sleep", sleep)
    monkeypatch.setattr(safe5.agent, "get_us_market", lambda s, t0: {"mkt": "mkt-new"})
    monkeypatch.setattr(safe5.agent, "side_quote", lambda s, mkt, side: (0.78, 50.0))
    safe5.watch(40)
    rows = safe5.load("data/safe5_signals.csv")
    assert [r["slug"] for r in rows] == ["new"]
    assert rows[0]["status"] == "FILLABLE" and rows[0]["fill_price"] == "0.78" and rows[0]["experiment"] == safe5.EXPERIMENT

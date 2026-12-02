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
        csv.writer(f).writerows([header, ["1970-01-01T00:16:00Z", "old", "100", "180", "Up", "0.7", "0.05", "m", "v21"]])
    monkeypatch.setattr(safe5, "CHECKS", path)
    clock = {"t": 1000.0}
    monkeypatch.setattr(safe5.time, "time", lambda: clock["t"])

    def sleep(s):
        clock["t"] += s
        if abs(clock["t"] - 1001.0) < 1e-9:                         # agent writes a SAFE row after 1 s
            with open(path, "a", newline="") as f:
                csv.writer(f).writerow(["1970-01-01T00:16:40Z", "new", "900", "120", "Down", "0.75", "0.06", "m", "v21"])
    monkeypatch.setattr(safe5.time, "sleep", sleep)
    monkeypatch.setattr(safe5.agent, "get_us_market", lambda s, t0: {"mkt": "mkt-new"})
    monkeypatch.setattr(safe5.agent, "side_quote", lambda s, mkt, side: (0.78, 50.0))
    safe5.watch(40)
    rows = safe5.load("data/safe5_signals.csv")
    assert [r["slug"] for r in rows] == ["new"]
    assert rows[0]["status"] == "FILLABLE" and rows[0]["fill_price"] == "0.78" and rows[0]["experiment"] == safe5.EXPERIMENT


# ---------- regression tests for ChatGPT's SAFE QC review (2026-12-02) ----------

def _settle(tmp_path, monkeypatch, rows, winners):
    monkeypatch.chdir(tmp_path)
    os.makedirs("data", exist_ok=True)
    with open("data/results.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["slug", "winner"])
        w.writeheader()
        w.writerows([{"slug": k, "winner": v} for k, v in winners.items()])
    safe5.save(rows)
    safe5.grade()
    return {r["slug"]: r for r in safe5.load("data/safe5_signals.csv")}


def test_every_delay_graded_even_when_primary_misses(tmp_path, monkeypatch):
    rows = [{"t_start": "1", "slug": "a", "side": "Up", "signal_status": "OK", "status": "EXPIRED", "fill_price": "",
             "status_5": "FILLABLE", "ask_5": "0.8", "status_10": "EXPIRED", "ask_10": "0.9",
             "status_20": "FILLABLE", "ask_20": "0.84", "status_30": "UNCONFIRMED", "ask_30": ""}]
    got = _settle(tmp_path, monkeypatch, rows, {"a": "Up"})["a"]
    assert got["result"] == "NO_TRADE" and got["pnl10"] == ""
    assert float(got["pnl10_5"]) == safe5.pnl10(0.8, True) and float(got["pnl10_20"]) == safe5.pnl10(0.84, True)
    assert got["pnl10_10"] == "" and got["pnl10_30"] == ""


def test_t_seen_is_taken_before_the_market_lookup(monkeypatch):
    clock = {"t": 5000.0}
    monkeypatch.setattr(safe5.time, "time", lambda: clock["t"])

    def slow_lookup(s, t0):
        clock["t"] += 2.5                                           # lookup takes 2.5 s
        return {"mkt": "m"}
    monkeypatch.setattr(safe5.agent, "get_us_market", slow_lookup)
    r = {"t_start": "4800", "slug": "a", "secs_left": "120", "safe_side": "Up", "safe_price": "0.7", "safe_ev": "0.05",
         "logged_utc": "1970-01-01T01:23:19Z"}                      # 4999 s
    w = safe5.start_watch(r, safe5.time.time(), None)
    assert w["t_seen"] == 5000.0 and w["signal_status"] == "OK" and w["mkt"] == "m"


def test_stale_signal_rejected_without_quotes(monkeypatch):
    called = []
    monkeypatch.setattr(safe5.agent, "get_us_market", lambda s, t0: called.append(1) or {"mkt": "m"})
    r = {"t_start": "4800", "slug": "a", "secs_left": "120", "safe_side": "Up", "safe_price": "0.7", "safe_ev": "0.05",
         "logged_utc": "1970-01-01T01:23:00Z"}                      # 4980 s, seen at 5000 -> 20 s late
    w = safe5.start_watch(r, 5000.0, None)
    assert w["signal_status"] == "STALE_SIGNAL" and not called and w["mkt"] is None


def test_quote_after_market_close_is_unconfirmed(monkeypatch):
    monkeypatch.setattr(safe5.agent, "side_quote", lambda s, m, side: (0.7, 10.0))
    w = {"t_start": "0", "t_seen": 295.0, "mkt": "m", "side": "Up", "signal_status": "OK",
         "asks": {}, "at": {}, "sizes": {}, "closed": {}}
    monkeypatch.setattr(safe5.time, "time", lambda: 305.0)          # round ended at 300
    safe5.poll(w, None, 305.0)
    assert w["asks"][10] is None and w["closed"][10] is True
    assert safe5.fill_status(0.7, 10.0, 10, closed=True) == (None, "UNCONFIRMED")


def test_slow_quote_answer_is_unconfirmed():
    assert safe5.fill_status(0.7, 13.2, 10) == (None, "UNCONFIRMED")   # answer arrived 3.2 s late


def test_verdict_locked_to_first_300_in_time_order():
    lose = [{"t_start": str(i), "result": "LOSS", "pnl10": "-10"} for i in range(300)]
    win = [{"t_start": str(1000 + i), "result": "WIN", "pnl10": "1000"} for i in range(50)]
    off, extra = safe5.official(win + lose)                         # input order must not matter
    assert len(off) == 300 and all(r["result"] == "LOSS" for r in off) and len(extra) == 50
    assert safe5.verdict(safe5.stats(off)) == "FAIL"


def test_block_ci_wider_when_rounds_are_correlated():
    rows = []
    for b in range(10):                                              # whole 4-hour blocks win or lose together
        for i in range(30):
            rows.append({"t_start": str(b * safe5.BLOCK_S + i * 300), "result": "WIN" if b % 2 else "LOSS",
                         "pnl10": "3" if b % 2 else "-2.5"})
    s = safe5.stats(rows)
    assert s["blocks"] == 10 and (s["hi"] - s["lo"]) > 2 * (s["hi_iid"] - s["lo_iid"])


def test_edge_at_entry_is_diagnostic_only():
    assert safe5.edge_at("0.8", "Up", 0.7) == round(0.8 - 0.7 - 0.095 * 0.7 * 0.3, 4)
    assert safe5.edge_at("0.2", "Down", 0.7) == round(0.8 - 0.7 - 0.095 * 0.7 * 0.3, 4)
    assert safe5.fill_status(0.84, 10.0, 10) == (0.84, "FILLABLE")   # negative entry edge would not block a fill

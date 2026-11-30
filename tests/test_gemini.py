"""Gemini second opinion: mocked HTTP only. Never calls Google, never needs a key."""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import requests  # noqa: E402
import team  # noqa: E402


class R:
    def __init__(self, code, text=None):
        self.status_code, self._t = code, text

    def json(self):
        return {"candidates": [{"content": {"parts": [{"text": self._t}]}}]}


def run(monkeypatch, tmp_path, post, t_start=1000, times=(1010.0, 1012.0)):
    monkeypatch.setattr(team, "KEY", "test-not-a-key")
    monkeypatch.setattr(team, "USAGE", str(tmp_path / "u.json"))
    monkeypatch.setattr(team, "LOG", str(tmp_path / "log.jsonl"))
    monkeypatch.setattr(team, "_MODEL", "gemini-test")
    monkeypatch.setattr(team.requests, "post", post)
    team.RESULTS.clear()
    clock = iter(times)
    team._second_opinion(t_start, {"bet": "Up"}, clock=lambda: next(clock))
    log = [json.loads(l) for l in open(tmp_path / "log.jsonl")]
    return team.drain()[0], log[-1]


def ok(verdict):
    return lambda *a, **k: R(200, json.dumps({"verdict": verdict, "why": "because"}))


def test_agree(monkeypatch, tmp_path):
    r, log = run(monkeypatch, tmp_path, ok("AGREE"))
    assert r["ai_verdict"] == "AGREE" and log["before_outcome"] and log["prompt_version"] == team.PROMPT_VERSION
    assert log["request_ts"] == 1010.0 and log["response_ts"] == 1012.0 and log["prediction_id"] == "5m-1000"
    assert team.opinion_text(r).startswith("👍")


def test_pass(monkeypatch, tmp_path):
    assert run(monkeypatch, tmp_path, ok("pass."))[0]["ai_verdict"] == "PASS"


def test_timeout(monkeypatch, tmp_path):
    def boom(*a, **k):
        raise requests.Timeout()
    r, log = run(monkeypatch, tmp_path, boom)
    assert r["ai_verdict"] == "SKIP" and log["error"] == "timeout" and team.opinion_text(r) is None


def test_malformed(monkeypatch, tmp_path):
    for body in ("not json", json.dumps({"verdict": "MAYBE"}), json.dumps({"why": "x"})):
        r, log = run(monkeypatch, tmp_path, lambda *a, b=body, **k: R(200, b))
        assert r["ai_verdict"] == "SKIP" and log["error"].startswith("malformed"), body


def test_http_429_pauses_for_the_day(monkeypatch, tmp_path):
    r, log = run(monkeypatch, tmp_path, lambda *a, **k: R(429))
    assert r["ai_verdict"] == "SKIP" and log["error"] == "429"
    assert json.load(open(tmp_path / "u.json")).get("stopped")


def test_late_answer_is_marked_and_not_scored(monkeypatch, tmp_path):
    r, log = run(monkeypatch, tmp_path, ok("AGREE"), t_start=1000, times=(1290.0, 1305.0))   # round ends at 1300
    assert r["ai_verdict"] == "LATE" and not log["before_outcome"] and team.opinion_text(r) is None


def test_scoring_ignores_gemini():
    """grade.py only reads AGREE/PASS rows for its separate Gemini table; the main result never uses ai_* fields."""
    import inspect, grade
    main_src = inspect.getsource(grade.research_lines).split("# 3 profitability after fees")[1].split("eq = peak")[0]
    assert "ai_verdict" not in main_src and "ai_" not in inspect.getsource(grade.bet_pnl)

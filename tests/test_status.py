"""Canonical status builder: parsing, live flag, and milestones announced once only (after real delivery)."""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "lab"))
import status_build as sb  # noqa: E402

FIVE = ("3. **Simulated profit after fees:** -109.40 on 89 trades of $10 · win rate 43% vs break-even 46%, "
        "95% range per trade -3.62 to +1.16\n5. **Max drawdown:** -157.53\nscreening milestone 89/100 · research target 89/300")
MAKER = ("**Verdict: FAILED.** First 100 fills: win 74.0% vs break-even 75.3% (-1.3 points, needed +3), P&L after fees -9.81.\n"
         "- Orders posted 172 · **filled 112** (65% fill rate) · no quote or data 60\n- P&L after fees **-2.92** on 112 fills")


def test_parsers():
    f, m = sb.five_min(FIVE), sb.maker(MAKER)
    assert (f["trades"], f["pnl_after_fees"], f["win_rate"], f["breakeven"], f["ci95_per_trade"], f["max_drawdown"]) == \
           (89, -109.40, 43, 46, [-3.62, 1.16], -157.53)
    assert (m["fills"], m["verdict"], m["first100"], m["pnl_after_fees_all"]) == (112, "FAILED", {"win": 74.0, "breakeven": 75.3, "pnl": -9.81}, -2.92)


def test_status_says_paper_and_disabled():
    st = sb.build()
    assert st["mode"] == "PAPER_ONLY" and st["live_execution"] == "DISABLED"
    assert st["strategy1"]["collecting"] is False


def test_milestones_once_and_only_after_delivery(monkeypatch, tmp_path):
    monkeypatch.setattr(sb, "SYS", str(tmp_path))
    real_jread = sb.jread
    monkeypatch.setattr(sb, "jread", lambda p, d=None: json.load(open(tmp_path / "milestones.json")) if p.endswith("milestones.json")
                        and (tmp_path / "milestones.json").exists() else (d if p.endswith("milestones.json") else real_jread(p, d)))
    monkeypatch.setattr(sb, "read", lambda p, d="": MAKER if "maker15" in p else FIVE if p.endswith("report.md") else "")
    monkeypatch.setattr(sb, "P", lambda *a: str(tmp_path / "_".join(a)) if a[0] in ("lab",) and len(a) > 1 and a[1] == "claude"
                        else os.path.join(ROOT, *a))
    os.makedirs(tmp_path / "lab_claude", exist_ok=True)
    calls = []

    class R:
        status_code = 204
    import requests
    monkeypatch.setattr(requests, "post", lambda *a, **k: calls.append(k["json"]) or R())
    monkeypatch.setenv("DISCORD_RESEARCH_WEBHOOK", "https://example.invalid/hook")
    sb.main(post=False)
    assert not calls and json.load(open(tmp_path / "milestones.json"))["announced"] == {}     # dry run records nothing
    sb.main(post=True)
    sb.main(post=True)
    assert len(calls) == 1 and "maker-100" in calls[0]["embeds"][0]["title"]                 # posted once, not twice


def test_maker_stopped_and_not_watched_for_freshness():
    m = sb.maker(MAKER)
    assert m["state"] == "STOPPED" and m["stopped"] == "2026-12-02"
    assert set(sb.FRESH_LIMIT_H) == {"5m tickets", "SAFE signals"}     # stopped collectors must not raise STALE alarms
    assert not os.path.exists(os.path.join(ROOT, ".github", "workflows", "maker15.yml"))


def test_safe5_status_parser():
    rep = ("**Verdict: NOT JUDGED (need 300 trades).** Screening look 12/100\n"
           "- Signals seen: 20 · settled: 18 · **trades at +10s: 12** · no trade: 6\n- **P&L after fees -3.40** at $10 a trade")
    s5 = sb.safe5(rep)
    assert (s5["state"], s5["trades"], s5["pnl_after_fees"], s5["verdict"]) == ("COLLECTING", 12, -3.40, "NOT JUDGED (need 300 trades)")
    assert sb.safe5("")["state"] == "NOT_STARTED"
